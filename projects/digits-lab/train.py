"""Reproduce Jozveh Python 11.4 locally; no network and no model deserialization."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform

import numpy as np
from sklearn.datasets import load_digits
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

SEED = 29


def prepare_digit(image):
    """Only accept one 8 by 8 finite numerical image, range 0 to 16 inclusive."""
    array = np.asarray(image, dtype=float)
    if array.shape != (8, 8):
        raise ValueError("Expected 8x8 pixels")
    if not np.isfinite(array).all() or array.min() < 0 or array.max() > 16:
        raise ValueError("Invalid pixel intensity")
    return array.reshape(1, 64)


def split_ids(y):
    ids = np.arange(len(y))
    return train_test_split(ids, test_size=0.2, stratify=y, random_state=SEED)


def make_search():
    steps = Pipeline([
        ("scale", StandardScaler()),
        ("model", LogisticRegression(max_iter=1500)),
    ])
    cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)
    return GridSearchCV(
        steps, {"model__C": [0.1, 1.0]}, scoring="f1_macro", cv=cv,
        n_jobs=1, refit=True, error_score="raise"
    )


def experiment():
    data = load_digits()
    X = np.concatenate([prepare_digit(image) for image in data.images], axis=0)
    y = data.target
    train, test = split_ids(y)
    dummy = DummyClassifier(strategy="most_frequent").fit(X[train], y[train])
    with threadpool_limits(limits=1):
        search = make_search().fit(X[train], y[train])
        predicted = search.predict(X[test])
    truth = y[test]
    baseline = dummy.predict(X[test])
    matrix = confusion_matrix(truth, predicted, labels=np.arange(10))
    errors = np.flatnonzero(predicted != truth)
    versions = {name: version(name) for name in ("numpy", "scipy", "scikit-learn", "threadpoolctl")}
    versions["python"] = platform.python_version()
    report = {
        "dataset": "scikit-learn load_digits | UCI Optical Recognition of Handwritten Digits (test subset)",
        "source": "https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html",
        "input": "one 8x8 image, 0..16 intensities in row-major order",
        "seed": SEED,
        "versions": versions,
        "split": {"train": len(train), "test": len(test)},
        "primary_metric": "macro F1 across digits 0 to 9",
        "cv": "3 folds stratified, shuffled; preprocessing fitted inside each fold",
        "candidates": [
            {"C": float(c), "mean_cv_macro_f1": float(score)}
            for c, score in zip(
                search.cv_results_["param_model__C"], search.cv_results_["mean_test_score"], strict=True
            )
        ],
        "parameters": search.best_params_,
        "scores": {
            "baseline_macro_f1": float(f1_score(truth, baseline, average="macro", zero_division=0)),
            "macro_f1": float(f1_score(truth, predicted, average="macro", zero_division=0)),
            "accuracy": float(accuracy_score(truth, predicted)),
        },
        "confusion_rows_true_columns_predicted": matrix.tolist(),
        "errors": [
            {"row": int(test[i]), "true": int(truth[i]), "predicted": int(predicted[i])}
            for i in errors
        ],
        "limitations": [
            "Row split, not a writer-independent benchmark.",
            "No evaluation on Persian digits, multi-digit numbers, smartphone photos or sensitive decisions.",
        ],
    }
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description="Reproduce the Jozveh 11.4 model card")
    parser.add_argument("--output", type=Path, help="Optional new file; never overwritten")
    args = parser.parse_args(argv)
    report = experiment()
    if args.output is not None:
        try:
            with args.output.open("x", encoding="utf-8") as file:
                json.dump(report, file, ensure_ascii=False, indent=2, allow_nan=False)
                file.write("\n")
        except OSError as exc:
            parser.error(str(exc))
    print(json.dumps(report["scores"], indent=2))
    print("held out:", report["split"]["test"], "mistakes:", len(report["errors"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
