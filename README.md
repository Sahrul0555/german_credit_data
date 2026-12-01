# Segmentasi Risiko Kredit Nasabah Bank Jerman

Aplikasi Streamlit untuk mengelompokkan nasabah menggunakan K-Means.

## Jalankan lokal

```bash
pip install -r requirements-local.txt
streamlit run app.py
```

## Struktur

Logika prapemrosesan berada di `src/preprocessing.py` dan digunakan bersama
oleh notebook serta aplikasi.

## Dataset

Dataset German Credit berisi 1000 baris dan ditempatkan di
`data/german_credit_data.csv`.

## Deployment Vercel

Deployment Vercel menggunakan entry point serverless FastAPI di `api/index.py`.
Streamlit tetap tersedia untuk aplikasi lokal karena Vercel tidak menjalankan
server WebSocket Streamlit secara native. `requirements.txt` hanya berisi
dependensi API yang dibutuhkan Vercel agar ukuran fungsi tetap kecil, sedangkan
`requirements-local.txt` menambahkan dependensi antarmuka Streamlit lokal.
Dashboard Vercel menyediakan navigasi, eksplorasi dataset, evaluasi dan profil
cluster, prediksi nasabah, serta informasi proyek menggunakan UI responsif
tanpa dependensi aset dari CDN.

1. Instal CLI: `npm install -g vercel`
2. Masuk: `vercel login`
3. Pratinjau: `vercel`
4. Produksi: `vercel --prod`
