"""Aplikasi Streamlit segmentasi risiko kredit nasabah bank Jerman."""

from pathlib import Path
import sys

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from preprocessing import (
    DATA_LIMITS,
    load_credit_data,
    validate_customer_input,
)
from predict import ModelLoaderError, load_artifacts, predict_customer
from plots import (
    create_elbow_chart,
    create_scatter_3d,
    create_silhouette_chart,
)


@st.cache_data
def load_data() -> pd.DataFrame:
    return load_credit_data(BASE_DIR / "data" / "german_credit_data.csv")


@st.cache_resource
def load_model():
    return load_artifacts(BASE_DIR)


st.set_page_config(
    page_title="Segmentasi Risiko Kredit",
    page_icon="💳",
    layout="wide",
)

st.title("Segmentasi Risiko Kredit Nasabah Bank Jerman")

pages = [
    "Beranda",
    "Eksplorasi Data",
    "Hasil Clustering",
    "Prediksi Nasabah Baru",
    "Tentang",
]
page = st.sidebar.radio("Navigasi", pages)

try:
    data = load_data()
except Exception as error:
    st.error(f"Data tidak dapat dimuat: {error}")
    st.stop()

if page == "Beranda":
    st.subheader("Latar belakang dan tujuan")
    st.write(
        "Aplikasi ini menggunakan K-Means untuk mengelompokkan nasabah "
        "berdasarkan usia, jumlah kredit, dan durasi pinjaman dalam bulan."
    )
    st.write(
        "Tujuannya adalah membantu eksplorasi pola segmen risiko kredit "
        "tanpa menggantikan penilaian kredit profesional."
    )
    st.info(
        "Pilih halaman Eksplorasi Data untuk melihat data, Hasil Clustering "
        "untuk melihat model, atau Prediksi Nasabah Baru untuk mencoba input."
    )

elif page == "Eksplorasi Data":
    st.subheader("Eksplorasi Data")
    purpose_filter = st.multiselect(
        "Filter tujuan kredit",
        sorted(data["Purpose"].dropna().unique()),
    )
    filtered = data.copy()
    if purpose_filter:
        filtered = filtered[filtered["Purpose"].isin(purpose_filter)]

    st.dataframe(filtered.head(100), use_container_width=True)
    st.subheader("Statistik deskriptif")
    st.dataframe(filtered[["Age", "Credit amount", "Duration"]].describe())

    import plotly.express as px

    numeric_column = st.selectbox(
        "Kolom distribusi",
        ["Age", "Credit amount", "Duration"],
    )
    st.plotly_chart(
        px.histogram(filtered, x=numeric_column, nbins=30),
        use_container_width=True,
    )

elif page == "Hasil Clustering":
    st.subheader("Hasil Clustering")
    try:
        model, scaler, profiles = load_model()
    except ModelLoaderError as error:
        st.error(str(error))
        st.stop()

    metrics = pd.DataFrame(profiles["metrics"])
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(create_elbow_chart(metrics), use_container_width=True)
    with col2:
        st.plotly_chart(create_silhouette_chart(metrics), use_container_width=True)

    st.write(
        f"K terpilih: **{profiles['selected_k']}**. "
        f"Silhouette K-Means: **{profiles['kmeans_silhouette']}**; "
        f"Silhouette Hierarchical Ward: **{profiles['ward_silhouette']}**."
    )

    cluster_data = data[
        ["Age", "Credit amount", "Duration"]
    ].copy()
    features = cluster_data.copy()
    features["Credit amount"] = __import__("numpy").log1p(
        features["Credit amount"]
    )
    features["Duration"] = __import__("numpy").log1p(features["Duration"])
    labels = model.predict(scaler.transform(features))
    cluster_data["cluster_id"] = labels
    name_by_id = {
        item["cluster_id"]: item["name"]
        for item in profiles["clusters"]
    }
    cluster_data["cluster_name"] = cluster_data["cluster_id"].map(name_by_id)
    st.plotly_chart(create_scatter_3d(cluster_data), use_container_width=True)

    st.subheader("Profil Cluster")
    st.dataframe(
        pd.DataFrame(profiles["clusters"]),
        use_container_width=True,
    )

elif page == "Prediksi Nasabah Baru":
    st.subheader("Prediksi Nasabah Baru")
    try:
        model, scaler, profiles = load_model()
    except ModelLoaderError as error:
        st.error(str(error))
        st.stop()

    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.number_input(
            "Usia",
            min_value=18,
            max_value=100,
            value=35,
        )
    with col2:
        credit_amount = st.number_input(
            "Jumlah kredit (DM)",
            min_value=0,
            max_value=100000,
            value=3000,
        )
    with col3:
        duration = st.number_input(
            "Durasi (bulan)",
            min_value=1,
            max_value=120,
            value=24,
        )

    warnings = validate_customer_input(age, credit_amount, duration)
    for warning in warnings:
        st.warning(warning)

    if st.button("Prediksi cluster", type="primary"):
        result = predict_customer(
            model,
            scaler,
            profiles,
            age,
            credit_amount,
            duration,
        )
        st.success(f"Cluster {result['cluster_id']}: {result['name']}")
        st.write(f"Tingkat risiko: **{result['risk_level']}**")
        st.write(result["summary"])

else:
    st.subheader("Tentang")
    st.write("**Dataset:** German Credit, 1000 baris.")
    st.write(
        "**Metode:** K-Means pada Age, Credit amount, dan Duration "
        "setelah log-transform dan StandardScaler."
    )
    st.write(
        "**Validasi:** inertia/elbow, Silhouette Score, Davies-Bouldin "
        "Index, dan pembanding Hierarchical Ward."
    )
    st.write("**Pembuat:** Sahrul Hidayat")
