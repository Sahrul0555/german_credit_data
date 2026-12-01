# ATURAN PROYEK: UTS Pembelajaran Mesin (Semester 5)

> File ini adalah panduan wajib untuk GitHub Copilot. Baca seluruh isi sebelum menulis atau mengubah kode. Jika ada instruksi yang bertentangan dengan file ini, ikuti file ini.

---

## 1. Konteks Proyek

- **Mata kuliah:** Pembelajaran Mesin, semester 5, proyek **individu**.
- **Tujuan:** membangun aplikasi web berbasis ML yang di-hosting, memakai **satu model** ML dari materi pertemuan 1-7.
- **Judul kerja:** Segmentasi Risiko Kredit Nasabah Bank Jerman Menggunakan K-Means Clustering Berbasis Aplikasi Web.
- **Dataset:** `german_credit_data.csv` (German Credit, Kaggle), 1000 baris.
- **Bahasa pemrograman:** Python 3.10+. Model dibangun dan diuji di **Google Colab**.
- **Bahasa antarmuka dan komentar:** Bahasa Indonesia. Nama variabel dan fungsi memakai bahasa Inggris (snake_case).

### Keputusan jalur model (centang salah satu, lalu hapus bagian jalur lain)

- [ ] **Jalur A: K-Means (clustering).** Dipakai jika dosen mengizinkan clustering.
- [ ] **Jalur B: supervised.** Decision Tree / Random Forest, dengan target yang jelas.

Aturan di bawah ditulis untuk **Jalur A**. Jika memakai Jalur B, ubah bagian 4 dan 6 sesuai target yang dipilih, dan jangan pernah memakai label hasil K-Means sebagai target classifier (sirkular).

---

## 2. Aturan Akademik (TIDAK BOLEH DILANGGAR)

1. Semua kode harus **ditulis asli**. Notebook referensi Kaggle (Topik Zulkarnain) hanya dipakai untuk memahami alur. **Dilarang menyalin kode atau teks markdown-nya**.
2. Copilot **hanya membantu kode dan struktur web**. Copilot **tidak boleh menulis teks artikel, abstrak, pembahasan, atau parafrase jurnal**. Artikel ditulis manual dan diparafrase sendiri (batas Turnitin < 25%, AI detection < 30%).
3. Jangan menambahkan sitasi atau referensi jurnal buatan. Jangan mengarang angka hasil. Semua angka di aplikasi dan laporan harus berasal dari eksekusi kode yang benar-benar dijalankan.
4. Komentar kode ditulis singkat dan menjelaskan alasan, bukan mengulang isi baris.

---

## 3. Struktur Repository

```
uts-ml-credit-segmentation/
├── app.py                      # entry point Streamlit
├── requirements.txt            # versi dipin
├── README.md                   # deskripsi, cara menjalankan, link demo
├── aturan.md                   # file ini
├── data/
│   └── german_credit_data.csv
├── model/
│   ├── kmeans_model.pkl
│   ├── scaler.pkl
│   └── cluster_profile.json    # nama, ringkasan, dan tingkat risiko tiap cluster
├── notebook/
│   └── UTS_ML_Colab.ipynb
├── src/
│   ├── preprocessing.py        # fungsi bersih dan transform (dipakai notebook dan app)
│   ├── predict.py              # muat model dan prediksi satu nasabah
│   └── plots.py                # fungsi grafik Plotly/Matplotlib
└── .streamlit/config.toml
```

Aturan struktur:
- Logika preprocessing **harus identik** di notebook dan di aplikasi. Letakkan di `src/preprocessing.py` dan impor dari kedua tempat, jangan menulis ulang.
- Jangan menaruh logika berat di `app.py`. Pisahkan ke `src/`.

---

## 4. Pipeline Model (Colab)

Urutan sel notebook, satu bagian per langkah dengan judul markdown:

1. **Setup:** impor, `RANDOM_STATE = 42`, cek versi library.
2. **Load data:** `pd.read_csv`, drop kolom `Unnamed: 0`.
3. **EDA:** `info()`, `describe()`, persentase missing, distribusi numerik dan kategorik, boxplot.
4. **Missing value:** kolom `Saving accounts` (~18,3%) dan `Checking account` (~39,4%) diisi kategori **"unknown"**, bukan modus.
5. **Seleksi fitur clustering:** `Age`, `Credit amount`, `Duration`. Kolom `Job` adalah kategori ordinal (0-3), jangan dilog-transform. Jika dipakai, perlakukan sebagai kategorik.
6. **Transformasi:** `np.log1p` pada fitur numerik yang miring (terutama `Credit amount` dan `Duration`), lalu `StandardScaler`. Simpan scaler.
7. **Pemilihan K:** uji K = 2 sampai 8. Hitung inertia (elbow), **Silhouette Score**, dan **Davies-Bouldin Index**. Tampilkan grafiknya. Pilih K dengan alasan tertulis dari metrik.
8. **Latih K-Means final:** `KMeans(n_clusters=K, n_init=10, random_state=RANDOM_STATE)`.
9. **Profil cluster:** hitung rata-rata fitur asli per cluster (balik log dengan `np.expm1`), ukuran cluster, dan distribusi `Purpose`, `Housing`, `Sex`.
10. **Pelabelan cluster:** beri nama berdasarkan karakteristik nyata (contoh: "Pinjaman kecil-singkat"). Tingkat risiko diturunkan dari aturan eksplisit yang ditulis di notebook (misalnya jumlah kredit dan durasi). Satuan `Duration` adalah **bulan**.
11. **Validasi:** bandingkan dengan Hierarchical (Ward) pada K yang sama sebagai pembanding, dan laporkan Silhouette keduanya. DBSCAN opsional.
12. **Simpan artefak:** `joblib.dump` untuk `kmeans_model.pkl` dan `scaler.pkl`, serta `cluster_profile.json`.

Aturan reproduksibilitas:
- Selalu set `random_state`.
- Versi scikit-learn di Colab **harus sama** dengan di `requirements.txt` (file `.pkl` sensitif versi). Cetak `sklearn.__version__` di notebook dan salin ke requirements.
- Jangan memakai fungsi usang (contoh: `Axes3D(fig)`, parameter `affinity` pada `AgglomerativeClustering`). Pakai `metric=` dan `fig.add_subplot(projection="3d")` atau Plotly.

---

## 5. Spesifikasi Aplikasi Web

**Framework:** Streamlit. **Hosting:** Streamlit Community Cloud atau Hugging Face Spaces (gratis, terhubung ke GitHub).

### Halaman
1. **Beranda:** judul, latar belakang singkat, tujuan, dan petunjuk penggunaan.
2. **Eksplorasi Data:** pratinjau tabel, statistik deskriptif, grafik distribusi, filter sederhana.
3. **Hasil Clustering:** grafik elbow dan Silhouette, scatter 2D/3D interaktif (Plotly) berwarna per cluster, tabel profil tiap cluster.
4. **Prediksi Nasabah Baru:** form input, tombol prediksi, keluaran cluster, nama, tingkat risiko, dan penjelasan singkat dari `cluster_profile.json`.
5. **Tentang:** dataset, metode, metrik evaluasi, dan identitas pembuat.

### Aturan UI dan kode web
- Muat model sekali dengan `@st.cache_resource`, dan data dengan `@st.cache_data`.
- Validasi input: batas usia, jumlah kredit, dan durasi mengikuti rentang di dataset (`Age` 19-75, `Duration` 4-72 bulan, `Credit amount` 250-18424). Tampilkan peringatan jika di luar rentang. Jangan crash.
- Tangani error file hilang atau model tidak termuat dengan `st.error` yang jelas.
- Tidak ada path absolut. Pakai `pathlib.Path(__file__).parent`.
- Tampilkan satuan yang benar (bulan, bukan hari) dan mata uang sesuai dataset (DM) bila disebut.
- Tampilan bersih, responsif, dan konsisten. Hindari kode CSS berlebihan.

---

## 6. Standar Kode

- Ikuti PEP 8. Gunakan type hint dan docstring singkat pada fungsi publik.
- Satu fungsi satu tugas. Hindari kode duplikat antara notebook dan app.
- Tidak ada API key, token, atau data pribadi di repository.
- Tambahkan `.gitignore` (`__pycache__/`, `.venv/`, `.ipynb_checkpoints/`).
- Pesan commit singkat dan jelas, contoh: `feat: tambah halaman prediksi nasabah`.

### `requirements.txt` (versi dipin, sesuaikan dengan Colab)
```
streamlit==<versi>
pandas==<versi>
numpy==<versi>
scikit-learn==<versi sama dengan Colab>
plotly==<versi>
matplotlib==<versi>
seaborn==<versi>
joblib==<versi>
```

---

## 7. Deployment

1. Push repository ke GitHub (publik).
2. Deploy di Streamlit Community Cloud: pilih repo, branch `main`, file utama `app.py`.
3. Uji link publik dari perangkat lain. Pastikan semua halaman termuat dan prediksi berjalan.
4. Tulis link aplikasi dan link repo di `README.md`.

---

## 8. Daftar Penyerahan (Definition of Done)

- [ ] Aplikasi web ter-hosting dan link berfungsi
- [ ] Repository GitHub rapi dengan README
- [ ] Notebook Colab berjalan dari atas ke bawah tanpa error
- [ ] Video demo (YouTube/Drive) menunjukkan seluruh fitur
- [ ] Artikel PDF dan DOC (Times New Roman 10, spasi 1, 2 kolom, 6-10 halaman)
- [ ] Laporan Turnitin (< 25%) dalam PDF dan DOCX
- [ ] Jurnal rujukan dikumpulkan di Drive dan tercatat di Mendeley
- [ ] Nama file penyerahan: `UTS_ML_Sahrul_Hidayat_301240023`

---

## 9. Cara Copilot Bekerja pada Proyek Ini

1. Kerjakan **satu tahap per permintaan** (misalnya: "buat `src/preprocessing.py`"), lalu tunggu pemeriksaan.
2. Sebelum menulis kode, tulis rencana singkat dalam 3-5 poin.
3. Jika ada ketidakjelasan (misalnya jalur A atau B belum dipilih), **tanyakan**, jangan berasumsi.
4. Setelah menulis kode, jelaskan singkat bagaimana cara mengujinya.
5. Jangan mengubah file di luar yang diminta. Jangan menambahkan library di luar daftar tanpa alasan.
