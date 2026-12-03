# SimComplexity

Aplikasi lokal untuk menganalisis kemiripan jawaban mahasiswa dari file notebook (`.ipynb`). SimComplexity mengekstrak jawaban dari notebook, menghitung kemiripan teks dengan TF-IDF dan cosine similarity, lalu menampilkan peringkat pasangan jawaban, detail jawaban asli, grafik distribusi, dan hasil ekspor.

Semua proses berjalan di komputer sendiri: backend FastAPI, metadata di SQLite, dan hasil analisis di filesystem. Tidak ada autentikasi dan tidak ada data yang dikirim ke layanan luar.

> Similarity di sini adalah **kemiripan teks yang bersifat deskriptif**, bukan bukti plagiarisme, bukan penilaian kebenaran jawaban, dan bukan penilaian makna.

## Fitur

- Kelola dataset: unggah banyak file `.ipynb` (drag-and-drop atau pilih file), validasi, dan lihat ringkasan hasil ekstraksi.
- Data mahasiswa: daftar NIM, tipe A1/A2, dan ketersediaan jawaban Q1–Q3.
- Analisis similarity: jalankan analisis dengan progres bertahap, lihat ringkasan statistik, dan ekspor hasil.
- Perbandingan jawaban: peringkat pasangan per kelompok, filter NIM, urutan similarity, bar visual, dan dialog jawaban asli.
- Riwayat analisis di dashboard, termasuk penghapusan analisis beserta artefaknya.
- Backup dan restore arsip analisis dengan validasi keamanan (menolak path traversal dan database tidak valid).
- Antarmuka responsif bertema neon dengan navigasi drawer di layar kecil, skip link, dan dukungan `prefers-reduced-motion`.

## Metode

Analisis mengikuti konfigurasi notebook `notebooks/04_tfidf.ipynb`:

| Parameter | Nilai |
| --- | --- |
| Tokenizer | `o\s*\([^)]*\)\|[a-z]+\d*\|\d+` |
| `token_pattern` | `None` |
| `lowercase` | `False` |
| `ngram_range` | `(1, 2)` |
| `use_idf` | `True` |
| `smooth_idf` | `True` |
| `sublinear_tf` | `False` |
| `norm` | `'l2'` |
| `min_df` | `1` |

Similarity dihitung dengan cosine similarity antar-vektor TF-IDF. Perbandingan **hanya dilakukan dalam grup yang sama** (`A1_Q1`–`A1_Q3`, `A2_Q1`–`A2_Q3`); tidak pernah membandingkan A1 dengan A2 atau Q1 dengan Q2/Q3.

## Struktur Repo

```
.
├── app/
│   ├── backend/          # FastAPI, SQLModel, Alembic, SQLite
│   │   ├── app/          # kode aplikasi (api, services, analysis, models)
│   │   ├── migrations/   # migrasi Alembic
│   │   ├── tests/        # pytest
│   │   └── requirements.txt
│   ├── frontend/         # React + TypeScript + Vite
│   └── storage/          # artefak analisis, backup, file sementara
├── docs/                 # PRD, arsitektur, database, desain, UML
├── notebooks/            # pipeline penelitian 00–08 dan dataset
└── .env.example
```

`docs/` adalah sumber kebenaran untuk kebutuhan produk. Implementasi aplikasi ada di `app/`.

## Prasyarat

- Python 3.10 atau lebih baru
- Node.js 18 atau lebih baru (disarankan 20+)
- SQLite (sudah termasuk di Python)

## Menjalankan Aplikasi

### 1. Backend

```bash
cd app/backend
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Backend berjalan di `http://127.0.0.1:8000`. Cek kesehatan:

```bash
curl http://127.0.0.1:8000/api/health
```

Dokumentasi API interaktif tersedia di `http://127.0.0.1:8000/docs`.

### 2. Frontend

Di terminal terpisah:

```bash
cd app/frontend
npm install
npm run dev
```

Buka `http://127.0.0.1:5173`. Vite mem-proxy `/api` ke backend `127.0.0.1:8000`.

### Konfigurasi

Salin `.env.example` menjadi `.env` bila perlu mengubah pengaturan:

| Variabel | Default | Keterangan |
| --- | --- | --- |
| `SIMCOMPLEXITY_HOST` | `127.0.0.1` | Alamat bind backend |
| `SIMCOMPLEXITY_PORT` | `8000` | Port backend |
| `SIMCOMPLEXITY_DATABASE_URL` | `sqlite:///./simcomplexity.db` | Path relatif dihitung dari `app/backend` |
| `SIMCOMPLEXITY_STORAGE_DIR` | `../storage` | Folder artefak; default `app/storage` |
| `SIMCOMPLEXITY_MAX_UPLOAD_MB` | `50` | Batas ukuran unggahan |

## Test dan Build

Backend (dari `app/backend`):

```bash
python -m pytest -q
```

Frontend (dari `app/frontend`):

```bash
npm test
npx tsc --noEmit
npm run build
```

Test backend memakai migrasi Alembic asli pada file SQLite sementara. Perubahan skema harus lewat migrasi baru, bukan `create_all`.

## Pipeline Penelitian

Notebook berurutan dan harus dijalankan dari folder `notebooks/` karena path bersifat relatif:

| Tahap | Notebook |
| --- | --- |
| Ekstraksi dan pemeriksaan dataset | `00_ekstraksi_dan_pemeriksaan_dataset.ipynb` |
| Pembersihan data | `01_data_cleaning.ipynb` |
| Preprocessing | `02_preprocessing.ipynb` |
| Eksplorasi data | `03_eksplorasi_data.ipynb` |
| TF-IDF | `04_tfidf.ipynb` |
| Cosine similarity | `05_cosine_similarity.ipynb` |
| Evaluasi | `06_evaluasi.ipynb` |
| Visualisasi | `07_visualisasi.ipynb` |
| Kesimpulan | `08_kesimpulan.ipynb` |

Sumber data mentah ada di `notebooks/dataset/A1` dan `notebooks/dataset/A2` (43 file per folder). Nama file memakai campuran `.ipynb` dan `.IPYNB`, jadi penanganan ekstensi harus case-insensitive.

## Baseline Dataset

- 63 mahasiswa: A1 = 29, A2 = 34
- 189 jawaban
- 6 grup: `A1_Q1` … `A2_Q3`
- 2.901 pasangan yang dibandingkan

Angka di atas mengacu pada hasil ekstraksi dan pembersihan, bukan jumlah file mentah.

## Batasan

- Hanya untuk penggunaan lokal di `127.0.0.1`; tidak ada autentikasi.
- Perbandingan hanya valid di dalam grup yang sama.
- Similarity bukan bukti plagiarisme dan tidak menggantikan penilaian akademik.
- Jangan mengubah notebook, dataset mentah, atau output `notebooks/hasil_*` saat mengerjakan aplikasi.

## Dokumentasi

- [PRD](docs/PRD.md) — kebutuhan produk dan kriteria penerimaan
- [Arsitektur](docs/Architecture.md) — rancangan backend dan frontend
- [Database](docs/Database.md) — skema dan aturan penyimpanan
- [DESIGN](docs/DESIGN.md) — spesifikasi halaman dan interaksi
- [Design System](docs/DesignSystem.md) — token warna, tipografi, komponen
- [UML](docs/UML.md) — diagram alur dan model

## Kredit

Proyek akademik untuk mata kuliah Pengenalan Pola. Dataset dan pipeline penelitian berasal dari notebook di folder `notebooks/`.
