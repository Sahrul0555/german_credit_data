"""Prapemrosesan bersama untuk notebook dan aplikasi."""

from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


CLUSTER_FEATURES = ["Age", "Credit amount", "Duration"]
LOG_FEATURES = ["Credit amount", "Duration"]
DATA_LIMITS = {
    "Age": (19, 75),
    "Credit amount": (250, 18424),
    "Duration": (4, 72),
}


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Buang kolom indeks dan isi kategori kosong dengan ``unknown``."""
    cleaned = data.copy()
    if "Unnamed: 0" in cleaned.columns:
        cleaned = cleaned.drop(columns=["Unnamed: 0"])

    for column in ("Saving accounts", "Checking account"):
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].fillna("unknown")
    return cleaned


def load_credit_data(path: str | Path) -> pd.DataFrame:
    """Muat dan bersihkan data kredit."""
    return clean_data(pd.read_csv(path))


def transform_features(data: pd.DataFrame, scaler) -> np.ndarray:
    """Log-transform fitur miring lalu lakukan scaling."""
    features = data.loc[:, CLUSTER_FEATURES].copy()
    for column in LOG_FEATURES:
        features[column] = np.log1p(features[column])
    return scaler.transform(features)


def fit_features(data: pd.DataFrame, scaler) -> np.ndarray:
    """Latih scaler dan kembalikan matriks fitur tertransformasi."""
    features = data.loc[:, CLUSTER_FEATURES].copy()
    for column in LOG_FEATURES:
        features[column] = np.log1p(features[column])
    return scaler.fit_transform(features)


def validate_customer_input(
    age: float, credit_amount: float, duration: float
) -> list[str]:
    """Periksa input terhadap rentang dataset."""
    warnings: list[str] = []
    values = {
        "Age": age,
        "Credit amount": credit_amount,
        "Duration": duration,
    }
    for name, value in values.items():
        minimum, maximum = DATA_LIMITS[name]
        if value < minimum or value > maximum:
            warnings.append(
                f"{name} di luar rentang dataset ({minimum}-{maximum})."
            )
    return warnings
