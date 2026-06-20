from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
SCALER_DIR = MODEL_DIR / "scalers"
LLM_MODEL_DIR = BASE_DIR / "llm_models"
THRESHOLD_FILE = MODEL_DIR / "optimal_thresholds.json"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
SCALER_DIR.mkdir(parents=True, exist_ok=True)
LLM_MODEL_DIR.mkdir(parents=True, exist_ok=True)


def _load_optimal_thresholds():
    """Load F2-optimized thresholds from training output. Returns empty dict if not found."""
    if THRESHOLD_FILE.exists():
        try:
            with open(THRESHOLD_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


_TRAINED_THRESHOLDS = _load_optimal_thresholds()


def get_threshold(disease_key: str) -> float:
    """Get the optimal threshold for a disease. Prefers trained F2-optimal threshold over config default."""
    if disease_key in _TRAINED_THRESHOLDS:
        return _TRAINED_THRESHOLDS[disease_key]
    return DISEASE_CONFIG.get(disease_key, {}).get("threshold", 0.35)

DISEASE_CONFIG = {
    "cardiovascular": {
        "csv_path": DATA_DIR / "heart.csv",
        "model_path": MODEL_DIR / "cardiovascular.joblib",
        "scaler_path": SCALER_DIR / "cardiovascular_scaler.joblib",
        "target_column": "target",
        "display_name": "Cardiovascular Disease",
        "threshold": 0.35,
        "features": [
            "age", "sex", "cp", "trestbps", "chol", "fbs",
            "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"
        ],
        "hyperparameters": {
            "n_estimators": 300,
            "max_depth": 12,
            "class_weight": "balanced",
            "random_state": 42,
            "n_jobs": -1,
        },
    },
    "diabetes": {
        "csv_path": DATA_DIR / "diabetes.csv",
        "model_path": MODEL_DIR / "diabetes.joblib",
        "scaler_path": SCALER_DIR / "diabetes_scaler.joblib",
        "target_column": "Outcome",
        "display_name": "Diabetes",
        "threshold": 0.35,
        "features": [
            "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
            "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
        ],
        "zero_impute_columns": [
            "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"
        ],
        "hyperparameters": {
            "n_estimators": 300,
            "max_depth": 6,
            "learning_rate": 0.05,
            "eval_metric": "aucpr",
            "random_state": 42,
            "n_jobs": -1,
        },
    },
    "kidney": {
        "csv_path": DATA_DIR / "kidney.csv",
        "model_path": MODEL_DIR / "kidney.joblib",
        "scaler_path": SCALER_DIR / "kidney_scaler.joblib",
        "target_column": "classification",
        "display_name": "Chronic Kidney Disease",
        "threshold": 0.35,
        "features": [
            "age", "bp", "sg", "al", "su", "rbc", "pc", "pcc", "ba",
            "bgr", "bu", "sc", "sod", "pot", "hemo", "pcv", "wc", "rc",
            "htn", "dm", "cad", "appet", "pe", "ane"
        ],
        "numeric_features": [
            "age", "bp", "sg", "al", "su", "bgr", "bu", "sc",
            "sod", "pot", "hemo", "pcv", "wc", "rc"
        ],
        "categorical_features": [
            "rbc", "pc", "pcc", "ba", "htn", "dm", "cad", "appet", "pe", "ane"
        ],
        "hyperparameters": {
            "n_estimators": 300,
            "max_depth": 15,
            "class_weight": "balanced",
            "random_state": 42,
            "n_jobs": -1,
        },
    },
    "liver": {
        "csv_path": DATA_DIR / "liver.csv",
        "model_path": MODEL_DIR / "liver.joblib",
        "scaler_path": SCALER_DIR / "liver_scaler.joblib",
        "target_column": "Dataset",
        "display_name": "Liver Disease",
        "threshold": 0.35,
        "features": [
            "Age", "Gender", "Total_Bilirubin", "Direct_Bilirubin",
            "Alkaline_Phosphotase", "Alamine_Aminotransferase",
            "Aspartate_Aminotransferase", "Total_Protiens",
            "Albumin", "Albumin_and_Globulin_Ratio"
        ],
        "hyperparameters": {
            "n_estimators": 300,
            "max_depth": 12,
            "class_weight": "balanced",
            "random_state": 42,
            "n_jobs": -1,
        },
    },
    "breast_cancer": {
        "csv_path": DATA_DIR / "breast_cancer.csv",
        "model_path": MODEL_DIR / "breast_cancer.joblib",
        "scaler_path": SCALER_DIR / "breast_cancer_scaler.joblib",
        "target_column": "target",
        "display_name": "Breast Cancer",
        "threshold": 0.35,
        "features": [
            "mean radius", "mean texture", "mean perimeter", "mean area",
            "mean smoothness", "mean compactness", "mean concavity",
            "mean concave points", "mean symmetry", "mean fractal dimension",
            "radius error", "texture error", "perimeter error", "area error",
            "smoothness error", "compactness error", "concavity error",
            "concave points error", "symmetry error", "fractal dimension error",
            "worst radius", "worst texture", "worst perimeter", "worst area",
            "worst smoothness", "worst compactness", "worst concavity",
            "worst concave points", "worst symmetry", "worst fractal dimension"
        ],
        "hyperparameters": {
            "n_estimators": 300,
            "max_depth": 5,
            "learning_rate": 0.05,
            "eval_metric": "aucpr",
            "random_state": 42,
            "n_jobs": -1,
        },
    },
}

KIDNEY_CATEGORICAL_MAP = {
    "rbc": {"normal": 0, "abnormal": 1},
    "pc": {"normal": 0, "abnormal": 1},
    "pcc": {"notpresent": 0, "present": 1},
    "ba": {"notpresent": 0, "present": 1},
    "htn": {"no": 0, "yes": 1},
    "dm": {"no": 0, "yes": 1},
    "cad": {"no": 0, "yes": 1},
    "appet": {"good": 0, "poor": 1},
    "pe": {"no": 0, "yes": 1},
    "ane": {"no": 0, "yes": 1},
}

LIVER_GENDER_MAP = {"Male": 1, "Female": 0}

LLM_CONFIG = {
    "model_filename": "Phi-3.1-mini-4k-instruct-Q5_K_L.gguf",
    "n_ctx": 4096,
    "n_gpu_layers": -1,
    "temperature": 0.1,
    "max_tokens": 512,
    "top_p": 0.9,
}
