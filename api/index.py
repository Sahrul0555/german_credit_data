"""Serverless entry point untuk deployment Vercel."""

from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR / "src"))

from predict import ModelLoaderError, load_artifacts, predict_customer


app = FastAPI(title="Segmentasi Risiko Kredit Nasabah")


class CustomerInput(BaseModel):
    age: float = Field(35, ge=18, le=100)
    credit_amount: float = Field(3000, ge=0, le=100000)
    duration: float = Field(24, ge=1, le=120)


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    """Tampilkan antarmuka prediksi sederhana."""
    html = """
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Segmentasi Risiko Kredit</title>
  <style>
    body { margin: 0; font-family: Arial, sans-serif; background: #f3f4f6; color: #111827; }
    main { max-width: 680px; margin: 48px auto; padding: 24px; }
    .card { background: white; border-radius: 12px; padding: 24px; box-shadow: 0 8px 24px rgba(0,0,0,.08); }
    .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
    label { display: block; font-weight: 700; margin-bottom: 6px; }
    input, button { width: 100%; box-sizing: border-box; padding: 10px; border-radius: 8px; }
    input { border: 1px solid #d1d5db; }
    button { margin-top: 16px; border: 0; background: #2563eb; color: white; font-weight: 700; cursor: pointer; }
    #result { margin-top: 18px; padding: 14px; background: #eff6ff; border-radius: 8px; }
    @media (max-width: 620px) { .grid { grid-template-columns: 1fr; } main { margin: 12px auto; } }
  </style>
</head>
<body>
  <main>
    <div class="card">
      <h1>Segmentasi Risiko Kredit</h1>
      <p>Masukkan karakteristik nasabah untuk memperoleh segmen K-Means.</p>
      <div class="grid">
        <div><label for="age">Usia</label><input id="age" type="number" value="35" min="18" max="100"></div>
        <div><label for="amount">Jumlah kredit (DM)</label><input id="amount" type="number" value="3000" min="0" max="100000"></div>
        <div><label for="duration">Durasi (bulan)</label><input id="duration" type="number" value="24" min="1" max="120"></div>
      </div>
      <button id="submit" onclick="predict()">Prediksi cluster</button>
      <div id="result" hidden></div>
    </div>
  </main>
  <script>
    async function predict() {
      const result = document.getElementById("result");
      result.hidden = false;
      result.textContent = "Memproses...";
      const payload = {
        age: Number(document.getElementById("age").value),
        credit_amount: Number(document.getElementById("amount").value),
        duration: Number(document.getElementById("duration").value)
      };
      const response = await fetch("/api/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(payload)
      });
      const body = await response.json();
      if (!response.ok) {
        result.textContent = body.detail || "Prediksi gagal.";
        return;
      }
      result.innerHTML = "<strong>Cluster " + body.cluster_id + ": " +
        body.name + "</strong><br>Tingkat risiko: " + body.risk_level +
        "<br>" + body.summary;
    }
  </script>
</body>
</html>
"""
    return HTMLResponse(html)


@app.post("/api/predict")
def predict(customer: CustomerInput) -> dict:
    """Jalankan prediksi dari artefak model."""
    try:
        model, scaler, profiles = load_artifacts(BASE_DIR)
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
        _, _, profiles = load_artifacts(BASE_DIR)
        return profiles
    except ModelLoaderError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
