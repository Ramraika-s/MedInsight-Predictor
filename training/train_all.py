import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import time
from training.train_cardiovascular import train as train_cardiovascular
from training.train_diabetes import train as train_diabetes
from training.train_kidney import train as train_kidney
from training.train_liver import train as train_liver
from training.train_breast_cancer import train as train_breast_cancer


def main():
    pipelines = [
        ("Cardiovascular", train_cardiovascular),
        ("Diabetes", train_diabetes),
        ("Kidney", train_kidney),
        ("Liver", train_liver),
        ("Breast Cancer", train_breast_cancer),
    ]

    results = {}
    total_start = time.time()

    for name, train_fn in pipelines:
        print(f"\n{'='*80}")
        print(f"  Training: {name}")
        print(f"{'='*80}")
        start = time.time()
        metrics = train_fn()
        elapsed = time.time() - start
        results[name] = {**metrics, "time": elapsed}
        print(f"  Completed in {elapsed:.2f}s")

    total_elapsed = time.time() - total_start

    print(f"\n{'='*80}")
    print(f"  CALIBRATED MODEL TRAINING SUMMARY")
    print(f"{'='*80}")
    print(f"{'Model':<20} {'Recall':>8} {'Prec':>8} {'F1':>8} {'F2':>8} {'AUC':>8} {'Brier':>8} {'Thresh':>8} {'Time':>8}")
    print(f"{'-'*88}")
    for name, m in results.items():
        print(
            f"{name:<20} "
            f"{m['recall']:>8.4f} "
            f"{m['precision']:>8.4f} "
            f"{m['f1']:>8.4f} "
            f"{m['f2']:>8.4f} "
            f"{m['auc']:>8.4f} "
            f"{m['brier']:>8.4f} "
            f"{m['threshold']:>8.2f} "
            f"{m['time']:>7.2f}s"
        )
    print(f"{'-'*88}")
    print(f"Total training time: {total_elapsed:.2f}s")
    print(f"All calibrated models saved to: models/")
    print(f"\nCalibration: RF models → Isotonic | XGBoost models → Sigmoid (Platt)")
    print(f"Thresholds: Optimized per-model via F2 Score maximization (Recall-First)")

    # Save optimal thresholds for runtime use
    import json
    from config import THRESHOLD_FILE
    name_to_key = {
        "Cardiovascular": "cardiovascular",
        "Diabetes": "diabetes",
        "Kidney": "kidney",
        "Liver": "liver",
        "Breast Cancer": "breast_cancer",
    }
    thresholds = {name_to_key[name]: m["threshold"] for name, m in results.items()}
    with open(THRESHOLD_FILE, "w") as f:
        json.dump(thresholds, f, indent=2)
    print(f"Optimal thresholds saved to: {THRESHOLD_FILE}")


if __name__ == "__main__":
    main()
