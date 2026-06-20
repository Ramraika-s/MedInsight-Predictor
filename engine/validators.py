import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from typing import Dict, List, Tuple, Optional


# Clinical boundary definitions: (min, max, unit, soft_min, soft_max)
# soft_min/soft_max define "unusual but possible" ranges that trigger warnings
# Values outside (min, max) are hard-blocked as biologically impossible
CLINICAL_BOUNDS = {
    "cardiovascular": {
        "age":      (1, 120, "years", 18, 100),
        "trestbps": (50, 300, "mm Hg", 80, 200),
        "chol":     (80, 800, "mg/dl", 100, 500),
        "thalach":  (40, 250, "bpm", 60, 220),
        "oldpeak":  (0.0, 10.0, "mm", 0.0, 6.5),
    },
    "diabetes": {
        "Pregnancies":              (0, 25, "count", 0, 17),
        "Glucose":                  (20, 500, "mg/dl", 44, 300),
        "BloodPressure":            (20, 200, "mm Hg", 40, 160),
        "SkinThickness":            (0, 110, "mm", 0, 80),
        "Insulin":                  (0, 1000, "mu U/ml", 0, 800),
        "BMI":                      (10.0, 80.0, "kg/m²", 13.0, 60.0),
        "DiabetesPedigreeFunction": (0.0, 3.0, "score", 0.05, 2.5),
        "Age":                      (1, 120, "years", 18, 100),
    },
    "kidney": {
        "age":  (1, 120, "years", 2, 100),
        "bp":   (30, 250, "mm Hg", 40, 200),
        "sg":   (1.000, 1.040, "ratio", 1.005, 1.025),
        "al":   (0, 5, "level", 0, 5),
        "su":   (0, 5, "level", 0, 5),
        "bgr":  (20, 600, "mg/dl", 50, 500),
        "bu":   (1.0, 500.0, "mg/dl", 5.0, 400.0),
        "sc":   (0.2, 80.0, "mg/dl", 0.4, 50.0),
        "sod":  (4.0, 170.0, "mEq/L", 100.0, 165.0),
        "pot":  (2.0, 55.0, "mEq/L", 2.5, 50.0),
        "hemo": (2.0, 20.0, "g/dl", 3.0, 18.0),
        "pcv":  (5, 60, "%", 9, 55),
        "wc":   (1000, 30000, "cells/cumm", 2000, 27000),
        "rc":   (1.5, 10.0, "millions/cmm", 2.0, 8.5),
    },
    "liver": {
        "Age":                         (1, 120, "years", 4, 100),
        "Total_Bilirubin":             (0.0, 100.0, "mg/dl", 0.1, 75.0),
        "Direct_Bilirubin":            (0.0, 30.0, "mg/dl", 0.0, 20.0),
        "Alkaline_Phosphotase":        (10, 3000, "IU/L", 50, 2200),
        "Alamine_Aminotransferase":    (1, 3000, "IU/L", 5, 2100),
        "Aspartate_Aminotransferase":  (1, 6000, "IU/L", 5, 5000),
        "Total_Protiens":              (1.0, 12.0, "g/dl", 2.0, 10.0),
        "Albumin":                     (0.1, 7.0, "g/dl", 0.5, 6.0),
        "Albumin_and_Globulin_Ratio":  (0.0, 5.0, "ratio", 0.1, 3.0),
    },
    "breast_cancer": {
        "mean radius":      (4.0, 35.0, "units", 5.0, 30.0),
        "mean texture":     (5.0, 45.0, "units", 9.0, 40.0),
        "mean perimeter":   (30.0, 260.0, "units", 40.0, 200.0),
        "mean area":        (100.0, 3000.0, "units", 140.0, 2600.0),
        "worst radius":     (5.0, 45.0, "units", 7.0, 37.0),
        "worst texture":    (8.0, 55.0, "units", 12.0, 50.0),
        "worst perimeter":  (35.0, 300.0, "units", 50.0, 260.0),
        "worst area":       (130.0, 5000.0, "units", 180.0, 4300.0),
    },
}


def validate_inputs(disease_key: str, input_dict: Dict[str, float]) -> Tuple[List[str], List[str]]:
    """
    Validates patient input values against clinical boundaries.
    
    Args:
        disease_key: The disease identifier.
        input_dict: Dictionary of feature name -> value.
        
    Returns:
        Tuple of (errors, warnings):
        - errors: List of hard-block messages for biologically impossible values.
        - warnings: List of soft-warning messages for unusual but possible values.
    """
    bounds = CLINICAL_BOUNDS.get(disease_key, {})
    errors = []
    warnings = []
    
    for feature, value in input_dict.items():
        if feature not in bounds:
            continue
            
        hard_min, hard_max, unit, soft_min, soft_max = bounds[feature]
        
        # Hard block: biologically impossible
        if value < hard_min or value > hard_max:
            errors.append(
                f"🚫 **{feature}** = {value} {unit} is biologically impossible. "
                f"Valid range: {hard_min}–{hard_max} {unit}."
            )
            continue
        
        # Soft warning: unusual but possible
        if value < soft_min or value > soft_max:
            warnings.append(
                f"⚠️ **{feature}** = {value} {unit} is clinically unusual. "
                f"Typical range: {soft_min}–{soft_max} {unit}. "
                f"Please verify this value is correct."
            )
    
    return errors, warnings


def get_bounds(disease_key: str, feature: str) -> Optional[Tuple[float, float, str]]:
    """
    Returns the hard clinical bounds for a specific feature.
    
    Args:
        disease_key: The disease identifier.
        feature: The feature name.
        
    Returns:
        Tuple of (min, max, unit) or None if no bounds defined.
    """
    bounds = CLINICAL_BOUNDS.get(disease_key, {})
    if feature in bounds:
        hard_min, hard_max, unit, _, _ = bounds[feature]
        return (hard_min, hard_max, unit)
    return None
