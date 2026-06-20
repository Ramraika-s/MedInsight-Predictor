import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import numpy as np
from xgboost import XGBClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    recall_score, f1_score, roc_auc_score, classification_report,
    brier_score_loss, fbeta_score, precision_score
)
import joblib
from config import DISEASE_CONFIG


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
    cfg = DISEASE_CONFIG["diabetes"]
    df = pd.read_csv(cfg["csv_path"])

    features = cfg["features"]
    target = cfg["target_column"]

    df = df[features + [target]].copy()

    for col in cfg["zero_impute_columns"]:
        df[col] = df[col].replace(0, np.nan)
        df[col].fillna(df[col].median(), inplace=True)

    for col in features:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col].fillna(df[col].median(), inplace=True)

    X = df[features].values
    y = df[target].values.astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    neg_count = np.sum(y_train == 0)
    pos_count = np.sum(y_train == 1)
    scale_pos = neg_count / pos_count if pos_count > 0 else 1.0

    params = dict(cfg["hyperparameters"])
    params["scale_pos_weight"] = scale_pos

    # Train base model
    base_model = XGBClassifier(**params)
    base_model.fit(X_train, y_train, verbose=False)

    # Wrap with sigmoid calibration (Platt scaling, better for XGBoost)
    calibrated_model = CalibratedClassifierCV(base_model, method="sigmoid", cv=5)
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

    print(f"[Diabetes] Recall: {recall:.4f} | Precision: {precision:.4f} | F1: {f1:.4f} | F2: {f2:.4f} | AUC-ROC: {auc:.4f} | Brier: {brier:.4f}")
    print(f"[Diabetes] F2-Optimal Threshold: {optimal_threshold}")
    print(classification_report(y_test, y_pred, target_names=["No Diabetes", "Diabetes"]))

    joblib.dump(calibrated_model, cfg["model_path"])
    joblib.dump(scaler, cfg["scaler_path"])

    return {"recall": recall, "precision": precision, "f1": f1, "f2": f2, "auc": auc, "brier": brier, "threshold": optimal_threshold}


if __name__ == "__main__":
    train()
