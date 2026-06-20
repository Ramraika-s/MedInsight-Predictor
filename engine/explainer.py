import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import io
from typing import List, Tuple, Any, Optional
import numpy as np
import shap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from config import DISEASE_CONFIG


def compute_shap_values(model: Any, scaled_input: np.ndarray, feature_names: List[str]) -> Optional[Any]:
    """
    Computes SHAP values using TreeExplainer.
    Returns None if computation fails due to edge cases.
    """
    try:
        base_model = model
        if hasattr(model, "calibrated_classifiers_"):
            base_model = model.calibrated_classifiers_[0].estimator
            
        explainer = shap.TreeExplainer(base_model)
        shap_values = explainer(scaled_input)

        if len(shap_values.shape) == 3:
            explanation = shap.Explanation(
                values=shap_values.values[0, :, 1],
                base_values=shap_values.base_values[0, 1],
                data=scaled_input[0],
                feature_names=feature_names,
            )
        else:
            explanation = shap.Explanation(
                values=shap_values.values[0],
                base_values=shap_values.base_values[0],
                data=scaled_input[0],
                feature_names=feature_names,
            )

        return explanation
    except Exception:
        return None


def generate_waterfall_plot(explanation: Any) -> Optional[io.BytesIO]:
    """
    Generates a SHAP waterfall plot and saves it to a BytesIO buffer.
    Returns None if generation fails or explanation is None.
    """
    if explanation is None:
        return None
        
    buf = io.BytesIO()
    try:
        shap.plots.waterfall(explanation, show=False)
        fig = plt.gcf()
        fig.patch.set_facecolor("white")
        fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
        buf.seek(0)
        return buf
    except Exception:
        buf.close()
        return None
    finally:
        plt.close("all")


def generate_force_plot(explanation: Any) -> Optional[io.BytesIO]:
    """
    Generates a SHAP force plot and saves it to a BytesIO buffer.
    Returns None if generation fails or explanation is None.
    """
    if explanation is None:
        return None
        
    buf = io.BytesIO()
    try:
        shap.force_plot(
            explanation.base_values,
            explanation.values,
            explanation.data,
            feature_names=explanation.feature_names,
            matplotlib=True,
            show=False,
        )
        fig = plt.gcf()
        fig.patch.set_facecolor("white")
        fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
        buf.seek(0)
        return buf
    except Exception:
        buf.close()
        return None
    finally:
        plt.close("all")


def generate_summary_bar_plot(explanation: Any) -> Optional[io.BytesIO]:
    """
    Generates a SHAP summary bar plot showing global feature importance.
    Returns None if generation fails or explanation is None.
    """
    if explanation is None:
        return None

    buf = io.BytesIO()
    try:
        shap.plots.bar(explanation, show=False)
        fig = plt.gcf()
        fig.patch.set_facecolor("white")
        fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
        buf.seek(0)
        return buf
    except Exception:
        buf.close()
        return None
    finally:
        plt.close("all")


def get_top_features(explanation: Any, n: int = 5) -> List[Tuple[str, float]]:
    """
    Extracts the top n contributing features.
    """
    if explanation is None:
        return []
        
    try:
        indices = np.argsort(np.abs(explanation.values))[::-1][:n]
        results = []
        for idx in indices:
            name = explanation.feature_names[idx]
            value = float(explanation.values[idx])
            results.append((name, value))
        return results
    except Exception:
        return []

