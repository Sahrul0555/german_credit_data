"""Memuat artefak model dan memprediksi satu nasabah."""

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

try:
    from .preprocessing import transform_features
except ImportError:
    from preprocessing import transform_features


class ModelLoaderError(RuntimeError):
    """Kesalahan saat memuat atau memakai artefak model."""


def load_artifacts(base_dir: Path) -> tuple[Any, Any, dict[str, Any]]:
    """Muat model, scaler, dan profil cluster."""
    model_path = base_dir / "model" / "kmeans_model.pkl"
    scaler_path = base_dir / "model" / "scaler.pkl"
    profile_path = base_dir / "model" / "cluster_profile.json"

    missing = [
        str(path)
        for path in (model_path, scaler_path, profile_path)
        if not path.exists()
    ]
    if missing:
        raise ModelLoaderError(
            "Artefak model belum lengkap: " + ", ".join(missing)
        )

    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    with profile_path.open("r", encoding="utf-8") as profile_file:
        profiles = json.load(profile_file)
    return model, scaler, profiles


def predict_customer(
    model: Any,
    scaler: Any,
    profiles: dict[str, Any],
    age: float,
    credit_amount: float,
    duration: float,
) -> dict[str, Any]:
    """Prediksi cluster untuk satu nasabah."""
    customer = pd.DataFrame(
        [{
            "Age": age,
            "Credit amount": credit_amount,
            "Duration": duration,
        }]
    )
    transformed = transform_features(customer, scaler)
    cluster_id = int(model.predict(transformed)[0])
    profile = next(
        item for item in profiles["clusters"] if item["cluster_id"] == cluster_id
    )
    return {
        "cluster_id": cluster_id,
        "name": profile["name"],
        "risk_level": profile["risk_level"],
        "summary": profile["summary"],
    }
