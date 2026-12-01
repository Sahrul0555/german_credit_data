"""Fungsi grafik Plotly untuk aplikasi."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def create_elbow_chart(metric_table: pd.DataFrame) -> go.Figure:
    """Buat grafik elbow K-Means."""
    figure = px.line(
        metric_table,
        x="k",
        y="inertia",
        markers=True,
        title="Elbow Method",
    )
    figure.update_layout(xaxis_title="Jumlah cluster (K)",
                         yaxis_title="Inertia")
    return figure


def create_silhouette_chart(metric_table: pd.DataFrame) -> go.Figure:
    """Buat grafik Silhouette dan Davies-Bouldin per K."""
    figure = px.line(
        metric_table,
        x="k",
        y=["silhouette", "davies_bouldin"],
        markers=True,
        title="Metrik Pemilihan K",
    )
    figure.update_layout(xaxis_title="Jumlah cluster (K)")
    return figure


def create_scatter_3d(data: pd.DataFrame) -> go.Figure:
    """Buat scatter 3D interaktif berwarna berdasarkan cluster."""
    return px.scatter_3d(
        data,
        x="Age",
        y="Credit amount",
        z="Duration",
        color="cluster_name",
        hover_data=["cluster_id"],
        title="Segmentasi Nasabah",
    )
