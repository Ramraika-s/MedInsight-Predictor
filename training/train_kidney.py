import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    recall_score, f1_score, roc_auc_score, classification_report,
    brier_score_loss, fbeta_score, precision_score
)
import joblib
from config import DISEASE_CONFIG, KIDNEY_CATEGORICAL_MAP


def _find_optimal_f2_threshold(y_true, y_proba, thresholds=None):
    """Find the threshold that maximizes the F2 score (recall-weighted)."""
    if thresholds is None:
        thresholds = np.arange(0.10, 0.80, 0.01)
    best_t, best_f2 = 0.35, 0.0
    for t in thresholds:
        preds = (y_proba >= t).astype(int)
        if preds.sum() == 0:
            continue
        f2 = fbeta_score(y_true, preds, beta=2, zero_division=0)
        if f2 > best_f2:
            best_f2 = f2
            best_t = t
    return float(round(best_t, 2))


def train():
    cfg = DISEASE_CONFIG["kidney"]
    df = pd.read_csv(cfg["csv_path"])

    if "id" in df.columns:
        df.drop(columns=["id"], inplace=True)

    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip().str.replace("\t", "")

    df.replace({"?": np.nan, "": np.nan}, inplace=True)

    target = cfg["target_column"]
    if target not in df.columns:
        for col in df.columns:
            if col.strip().lower() in ("classification", "class"):
                df.rename(columns={col: target}, inplace=True)
                break

    df[target] = df[target].astype(str).str.strip().str.replace("\t", "")
    df[target] = df[target].map(lambda x: 1 if x.lower().startswith("ckd") and "not" not in x.lower() else 0)

    for col in cfg["categorical_features"]:
        if col in df.columns:
            mapping = KIDNEY_CATEGORICAL_MAP.get(col, {})
            df[col] = df[col].astype(str).str.strip().str.lower()
            df[col] = df[col].map(mapping)

    for col in cfg["numeric_features"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    features = cfg["features"]

    for col in cfg["numeric_features"]:
        if col in df.columns:
            df[col].fillna(df[col].median(), inplace=True)

    for col in cfg["categorical_features"]:
        if col in df.columns:
            mode_val = df[col].mode()
            fill_val = mode_val.iloc[0] if len(mode_val) > 0 else 0
            df[col].fillna(fill_val, inplace=True)

    df.dropna(subset=[target], inplace=True)

    for col in features:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col].fillna(df[col].median() if not pd.isna(df[col].median()) else 0, inplace=True)

    X = df[features].values.astype(float)
    y = df[target].values.astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train base model
    base_model = RandomForestClassifier(**cfg["hyperparameters"])
    base_model.fit(X_train, y_train)

    # Wrap with isotonic calibration
    calibrated_model = CalibratedClassifierCV(base_model, method="isotonic", cv=5)
    calibrated_model.fit(X_train, y_train)

    # Evaluate calibrated model
    y_proba = calibrated_model.predict_proba(X_test)[:, 1]

    # Find F2-optimal threshold
    optimal_threshold = _find_optimal_f2_threshold(y_test, y_proba)
    y_pred = (y_proba >= optimal_threshold).astype(int)

    recall = recall_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred)
    f2 = fbeta_score(y_test, y_pred, beta=2, zero_division=0)
    auc = roc_auc_score(y_test, y_proba)
    brier = brier_score_loss(y_test, y_proba)

    print(f"[Kidney] Recall: {recall:.4f} | Precision: {precision:.4f} | F1: {f1:.4f} | F2: {f2:.4f} | AUC-ROC: {auc:.4f} | Brier: {brier:.4f}")
    print(f"[Kidney] F2-Optimal Threshold: {optimal_threshold}")
    print(classification_report(y_test, y_pred, target_names=["No CKD", "CKD"]))

    joblib.dump(calibrated_model, cfg["model_path"])
    joblib.dump(scaler, cfg["scaler_path"])

    return {"recall": recall, "precision": precision, "f1": f1, "f2": f2, "auc": auc, "brier": brier, "threshold": optimal_threshold}


if __name__ == "__main__":
    train()
