"""Melatih model K-Means dan menyimpan artefak."""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import davies_bouldin_score, silhouette_score
from sklearn.preprocessing import StandardScaler

try:
    from .preprocessing import CLUSTER_FEATURES, clean_data, fit_features
except ImportError:
    from preprocessing import CLUSTER_FEATURES, clean_data, fit_features


RANDOM_STATE = 42


def evaluate_clusters(
    features: np.ndarray,
    k_values: range = range(2, 9),
) -> tuple[pd.DataFrame, int]:
    """Hitung inertia, Silhouette, dan Davies-Bouldin untuk tiap K."""
    rows = []
    for k in k_values:
        model = KMeans(
            n_clusters=k,
            n_init=10,
            random_state=RANDOM_STATE,
        )
        labels = model.fit_predict(features)
        rows.append({
            "k": k,
            "inertia": model.inertia_,
            "silhouette": silhouette_score(features, labels),
            "davies_bouldin": davies_bouldin_score(features, labels),
        })
    metrics = pd.DataFrame(rows)
    selected_k = int(
        metrics.sort_values(
            ["silhouette", "davies_bouldin"],
            ascending=[False, True],
        ).iloc[0]["k"]
    )
    return metrics, selected_k


def risk_profile(age: float, credit_amount: float, duration: float) -> tuple[str, str]:
    """Turunkan nama dan tingkat risiko dari aturan nilai asli."""
    if credit_amount >= 5000 or duration >= 36:
        return "Pinjaman besar-panjang", "Tinggi"
    if credit_amount >= 3000 or duration >= 24:
        return "Pinjaman menengah", "Sedang"
    return "Pinjaman kecil-singkat", "Rendah"


def build_profiles(
    data: pd.DataFrame,
    labels: np.ndarray,
) -> dict:
    """Buat profil ringkas setiap cluster."""
    profiles = []
    profiled = data.copy()
    profiled["cluster_id"] = labels

    for cluster_id in sorted(profiled["cluster_id"].unique()):
        subset = profiled[profiled["cluster_id"] == cluster_id]
        averages = subset[CLUSTER_FEATURES].mean()
        name, risk = risk_profile(
            float(averages["Age"]),
            float(averages["Credit amount"]),
            float(averages["Duration"]),
        )
        profiles.append({
            "cluster_id": int(cluster_id),
            "name": name,
            "risk_level": risk,
            "summary": (
                f"Rata-rata usia {averages['Age']:.1f} tahun, "
                f"kredit {averages['Credit amount']:,.0f} DM, "
                f"dan durasi {averages['Duration']:.1f} bulan."
            ),
            "size": int(len(subset)),
            "age_mean": round(float(averages["Age"]), 2),
            "credit_amount_mean": round(
                float(averages["Credit amount"]), 2
            ),
            "duration_mean": round(
                float(averages["Duration"]), 2
            ),
            "purpose_distribution": subset["Purpose"].value_counts(
                normalize=True
            ).mul(100).round(2).to_dict(),
            "housing_distribution": subset["Housing"].value_counts(
                normalize=True
            ).mul(100).round(2).to_dict(),
            "sex_distribution": subset["Sex"].value_counts(
                normalize=True
            ).mul(100).round(2).to_dict(),
        })

    return {
        "selected_k": int(profiled["cluster_id"].nunique()),
        "risk_rule": (
            "Tinggi bila rata-rata kredit cluster >= 5000 DM atau "
            "durasi >= 36 bulan; sedang bila kredit >= 3000 DM atau "
            "durasi >= 24 bulan; selain itu rendah."
        ),
        "clusters": profiles,
    }


def train_and_save(data_path: Path, output_dir: Path) -> dict:
    """Latih model, bandingkan Ward, dan simpan artefak."""
    data = clean_data(pd.read_csv(data_path))
    scaler = StandardScaler()
    features = fit_features(data, scaler)
    metrics, selected_k = evaluate_clusters(features)

    model = KMeans(
        n_clusters=selected_k,
        n_init=10,
        random_state=RANDOM_STATE,
    )
    labels = model.fit_predict(features)
    ward = AgglomerativeClustering(
        n_clusters=selected_k,
        metric="euclidean",
        linkage="ward",
    )
    ward_labels = ward.fit_predict(features)

    output_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_dir / "kmeans_model.pkl")
    joblib.dump(scaler, output_dir / "scaler.pkl")

    profiles = build_profiles(data, labels)
    profiles["metrics"] = metrics.to_dict(orient="records")
    profiles["kmeans_silhouette"] = round(
        float(silhouette_score(features, labels)), 6
    )
    profiles["ward_silhouette"] = round(
        float(silhouette_score(features, ward_labels)), 6
    )
    profiles["selected_k"] = selected_k
    with (output_dir / "cluster_profile.json").open(
        "w", encoding="utf-8"
    ) as profile_file:
        json.dump(profiles, profile_file, ensure_ascii=False, indent=2)

    return {
        "metrics": metrics,
        "profiles": profiles,
        "labels": labels,
    }


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parents[1]
    result = train_and_save(
        base_dir / "data" / "german_credit_data.csv",
        base_dir / "model",
    )
    print(result["metrics"].to_string(index=False))
