"""Serverless entry point untuk deployment Vercel."""

from functools import lru_cache
import json
from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR / "api"))
sys.path.insert(0, str(BASE_DIR / "src"))

from predict import ModelLoaderError, load_artifacts, predict_customer
from preprocessing import load_credit_data, transform_features
from ui import HOME_HTML


app = FastAPI(title="Segmentasi Risiko Kredit Nasabah")


class CustomerInput(BaseModel):
    age: float = Field(35, ge=18, le=100)
    credit_amount: float = Field(3000, ge=0, le=100000)
    duration: float = Field(24, ge=1, le=120)


@lru_cache(maxsize=1)
def get_artifacts():
    """Muat artefak sekali per instance serverless."""
    return load_artifacts(BASE_DIR)


@lru_cache(maxsize=1)
def get_dataset() -> pd.DataFrame:
    """Muat dataset bersih sekali per instance serverless."""
    return load_credit_data(BASE_DIR / "data" / "german_credit_data.csv")


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    """Tampilkan dashboard interaktif."""
    return HTMLResponse(HOME_HTML)


@app.post("/api/predict")
def predict(customer: CustomerInput) -> dict:
    """Jalankan prediksi dari artefak model."""
    try:
        model, scaler, profiles = get_artifacts()
        return predict_customer(
            model,
            scaler,
            profiles,
            customer.age,
            customer.credit_amount,
            customer.duration,
        )
    except ModelLoaderError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Prediksi gagal: {error}") from error


@app.get("/api/profile")
def profile() -> dict:
    """Kembalikan profil cluster."""
    try:
        _, _, profiles = get_artifacts()
        return profiles
    except ModelLoaderError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


@app.get("/api/data")
def data_preview() -> dict:
    """Kembalikan data yang dibutuhkan dashboard dan hasil cluster."""
    try:
        data = get_dataset()
        model, scaler, _ = get_artifacts()
        transformed = transform_features(data, scaler)
        labels = model.predict(transformed)
        records = data.copy()
        records["cluster_id"] = labels.astype(int)
        return {
            "row_count": int(len(records)),
            "records": json.loads(records.to_json(orient="records")),
        }
    except ModelLoaderError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except FileNotFoundError as error:
        raise HTTPException(
            status_code=503,
            detail="Dataset tidak ditemukan pada deployment.",
        ) from error
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Data dashboard gagal dimuat: {error}",
        ) from error
