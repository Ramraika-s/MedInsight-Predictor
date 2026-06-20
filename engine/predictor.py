import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from typing import Tuple, Dict, Any
import numpy as np
import pandas as pd
import joblib
import streamlit as st
from config import DISEASE_CONFIG, get_threshold

@st.cache_resource(show_spinner=False)
def load_model(disease_key: str) -> Tuple[Any, Any]:
    """
    Loads and caches the ML model and scaler for a given disease.
    
    Args:
        disease_key (str): The identifier for the disease (e.g. 'cardiovascular').
        
    Returns:
        Tuple[Any, Any]: A tuple containing the loaded model and scaler.
    """
    cfg = DISEASE_CONFIG[disease_key]
    try:
        model = joblib.load(cfg["model_path"])
        scaler = joblib.load(cfg["scaler_path"])
        return model, scaler
    except FileNotFoundError:
        st.error(f"Failed to load models for {disease_key}. Please ensure that the models have been generated and are present in the 'models/' directory.")
        st.stop()


def predict(disease_key: str, input_dict: Dict[str, float]) -> Tuple[int, float, np.ndarray]:
    """
    Predicts the disease risk based on the input features.
    
    Args:
        disease_key (str): The identifier for the disease.
        input_dict (Dict[str, float]): A dictionary mapping feature names to their values.
        
    Returns:
        Tuple[int, float, np.ndarray]: A tuple containing the prediction (0 or 1), 
                                       the probability of class 1, and the scaled features.
    """
    cfg = DISEASE_CONFIG[disease_key]
    model, scaler = load_model(disease_key)

    features = cfg["features"]
    values = []
    
    # Enforce strict feature ordering as defined in config.py
    for f in features:
        val = input_dict.get(f)
        if val is None:
            import logging
            logging.warning(f"Feature '{f}' missing from input for {disease_key}, defaulting to 0.0")
            val = 0.0
        try:
            val = float(val)
        except (ValueError, TypeError):
            raise ValueError(
                f"Invalid value for feature '{f}': '{val}'. "
                f"Expected a numeric value for {disease_key} prediction."
            )
        values.append(val)

    X = np.array(values).reshape(1, -1)
    X_scaled = scaler.transform(X)

    probability = model.predict_proba(X_scaled)[0, 1]
    prediction = int(probability >= get_threshold(disease_key))

    return prediction, float(probability), X_scaled
