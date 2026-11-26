# Architecture.md

# SimComplexity — Software Architecture

## 1. Overview

SimComplexity adalah aplikasi web lokal untuk mengeksplorasi hasil penelitian dan menjalankan analisis kemiripan jawaban mahasiswa menggunakan metode TF-IDF dan Cosine Similarity.

Aplikasi menggunakan arsitektur **client-server** dengan pemisahan frontend dan backend dalam satu repository (monorepo).

Frontend bertanggung jawab terhadap antarmuka pengguna dan interaksi. Backend bertanggung jawab terhadap pengelolaan data, ekstraksi notebook, preprocessing, perhitungan similarity, visualisasi, dan penyimpanan hasil.

### 1.1 Technology stack

| Layer             | Technology                    | Responsibility                |
| ----------------- | ----------------------------- | ----------------------------- |
| Frontend          | React                         | UI dan interaksi              |
| Frontend language | TypeScript                    | Type safety                   |
| Frontend tooling  | Vite                          | Development server dan build  |
| Styling           | Tailwind CSS + Custom CSS     | Styling UI                    |
| Frontend state    | React Context + Hooks         | Global dan local state        |
| Backend           | FastAPI                       | REST API                      |
| Backend language  | Python 3.11                   | Pemrosesan data dan analisis  |
| Data processing   | Pandas, NumPy                 | Pengolahan data               |
| Notebook parsing  | nbformat                      | Membaca Jupyter Notebook      |
| Machine learning  | scikit-learn                  | TF-IDF dan Cosine Similarity  |
| Visualization     | Matplotlib, Seaborn           | Pembuatan grafik              |
| Database          | SQLite                        | Metadata dan riwayat analisis |
| ORM               | SQLModel                      | Mapping database              |
| Migration         | Alembic                       | Database schema migration     |
| Frontend testing  | Vitest, React Testing Library | Pengujian frontend            |
| Backend testing   | pytest                        | Pengujian backend             |

### 1.2 Architectural principles

1. **Separation of concerns:** setiap layer memiliki tanggung jawab yang jelas.
2. **Modular backend:** setiap proses analisis dipisahkan menjadi modul.
3. **Research consistency:** konfigurasi preprocessing dan similarity mengikuti pipeline penelitian.
4. **Local-first:** seluruh proses dan penyimpanan berjalan pada komputer pengguna.
5. **Traceable analysis:** setiap proses analisis memiliki ID, status, waktu, dan lokasi hasil.
6. **Data integrity:** metadata dan file hasil dikelola secara konsisten.
7. **Extensibility:** modul dapat dikembangkan tanpa mengubah keseluruhan aplikasi.

---

## 2. High-Level Architecture

### 2.1 System architecture

```mermaid
flowchart TB
    User["Dosen"]
    Browser["Web Browser"]
    Frontend["React + TypeScript + Vite"]
    API["FastAPI REST API"]

    Services["Service Layer"]
    Extractor["Notebook Extractor"]
    Preprocess["Preprocessing Service"]
    Similarity["Similarity Service"]
    Visualization["Visualization Service"]
    Backup["Backup Service"]

    Database[("SQLite Database")]
    Storage[("Local Storage Folder")]
    Research["Existing Research Outputs"]

    User --> Browser
    Browser --> Frontend
    Frontend <-->|"HTTP / JSON / Multipart"| API

    API --> Services
    Services --> Extractor
    Services --> Preprocess
    Services --> Similarity
    Services --> Visualization
    Services --> Backup

    Services <--> Database
    Extractor --> Preprocess
    Preprocess --> Similarity
    Similarity --> Visualization

    Services <--> Storage
    Services --> Research
```

### 2.2 Architecture explanation

**Frontend**

- Menampilkan seluruh halaman aplikasi.
- Mengelola navigasi dan interaksi pengguna.
- Mengirim request ke backend.
- Menampilkan progress analisis.
- Menampilkan tabel, grafik, dan perbandingan jawaban.

**API Layer**

- Menerima request dari frontend.
- Melakukan validasi input.
- Memanggil service yang sesuai.
- Mengembalikan response JSON.
- Mengelola akses ke file hasil analisis.

**Service Layer**

- Mengatur alur bisnis aplikasi.
- Mengelola dataset dan mahasiswa.
- Mengelola lifecycle analisis.
- Menghubungkan proses ekstraksi, preprocessing, similarity, dan visualisasi.

**Analysis Engine**

- Membaca notebook.
- Mengekstraksi jawaban.
- Melakukan preprocessing.
- Membentuk TF-IDF.
- Menghitung Cosine Similarity.
- Menghasilkan statistik dan ranking.

**Database**

- Menyimpan metadata dataset.
- Menyimpan data mahasiswa.
- Menyimpan riwayat analisis.
- Menyimpan status dan referensi file hasil.

**Storage**

- Menyimpan CSV, PNG, metadata JSON, dan file hasil analisis lainnya.
- Mengelompokkan hasil berdasarkan `analysis_id`.

**Existing Research Outputs**

- Menyediakan hasil penelitian yang sudah tersedia.
- Dibaca sebagai sumber data eksplorasi.
- Tidak dimodifikasi oleh aplikasi.

---

## 3. Repository Structure

Aplikasi ditempatkan di dalam direktori proyek `UAS` tanpa mengubah notebook dan direktori hasil penelitian yang sudah ada.

Struktur yang disarankan:

```text
UAS/
│
├── dataset/
│   ├── A1/
│   └── A2/
│
├── hasil_cosine_similarity/
├── hasil_eksplorasi/
├── hasil_ekstraksi/
├── hasil_evaluasi/
├── hasil_kesimpulan/
├── hasil_pembersihan/
├── hasil_preprocessing/
├── hasil_tfidf/
├── hasil_visualisasi/
│
├── pemeriksaan_hasil_notebook_00_06/
│
├── 00_ekstraksi_dan_pemeriksaan_dataset.ipynb
├── 01_...
├── ...
├── 08_kesimpulan.ipynb
│
├── app/
│   ├── frontend/
│   │   ├── public/
│   │   ├── src/
│   │   │   ├── assets/
│   │   │   ├── components/
│   │   │   ├── layouts/
│   │   │   ├── pages/
│   │   │   ├── features/
│   │   │   ├── hooks/
│   │   │   ├── contexts/
│   │   │   ├── services/
│   │   │   ├── types/
│   │   │   ├── utils/
│   │   │   ├── App.tsx
│   │   │   └── main.tsx
│   │   │
│   │   ├── index.html
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   └── vite.config.ts
│   │
│   ├── backend/
│   │   ├── app/
│   │   │   ├── api/
│   │   │   │   ├── routes/
│   │   │   │   └── dependencies.py
│   │   │   │
│   │   │   ├── core/
│   │   │   │   ├── config.py
│   │   │   │   ├── database.py
│   │   │   │   └── exceptions.py
│   │   │   │
│   │   │   ├── models/
│   │   │   ├── schemas/
│   │   │   ├── services/
│   │   │   ├── analysis/
│   │   │   ├── repositories/
│   │   │   ├── utils/
│   │   │   └── main.py
│   │   │
│   │   ├── migrations/
│   │   ├── tests/
│   │   └── requirements.txt
│   │
│   └── storage/
│       ├── analyses/
│       ├── backups/
│       └── temp/
│
├── .env
├── .env.example
├── .gitignore
├── package.json
├── PRD.md
├── DESIGN.md
├── DesignSystem.md
├── Architecture.md
├── Database.md
└── UML.md
```

Catatan:

- Struktur di atas merupakan target struktur implementasi, bukan klaim bahwa seluruh direktori tersebut sudah tersedia.
- Direktori notebook dan hasil penelitian yang sudah ada dipertahankan.
- Aplikasi tidak boleh menimpa atau mengubah notebook penelitian.
- `storage/` digunakan untuk data operasional aplikasi.
- Database SQLite ditempatkan pada direktori backend atau lokasi lokal yang dikonfigurasi.
- File database, hasil analisis, file sementara, dan backup tidak dimasukkan ke Git secara default.

---

## 4. Frontend Architecture

### 4.1 Overview

Frontend menggunakan React dan TypeScript dengan Vite sebagai development tooling.

Frontend berkomunikasi dengan backend melalui REST API.

### 4.2 Frontend modules

| Module        | Responsibility                    |
| ------------- | --------------------------------- |
| `components/` | Reusable UI components            |
| `layouts/`    | Layout utama dan sidebar          |
| `pages/`      | Halaman utama aplikasi            |
| `features/`   | Fitur berdasarkan domain aplikasi |
| `hooks/`      | Custom React hooks                |
| `contexts/`   | Global state                      |
| `services/`   | API client dan request            |
| `types/`      | TypeScript interfaces             |
| `utils/`      | Helper functions                  |
| `assets/`     | Asset visual                      |

### 4.3 Pages

Frontend memiliki lima halaman utama:

1. Dashboard.
2. Data Mahasiswa.
3. Analisis Similarity.
4. Perbandingan Jawaban.
5. Tentang Penelitian.

Setiap halaman menggunakan komponen yang dapat digunakan kembali.

### 4.4 State management

React Context dan React Hooks digunakan untuk mengelola state.

Global state yang disarankan:

- Dataset yang sedang dipilih.
- Riwayat analisis yang sedang dibuka.
- Status proses analisis.
- Preferensi navigasi yang diperlukan.

Local state digunakan untuk:

- Search.
- Filter.
- Sorting.
- Tab aktif.
- Pasangan jawaban yang dipilih.
- Kondisi modal.
- Form upload.

Data hasil analisis utama tetap diambil dari backend, bukan dijadikan satu-satunya sumber kebenaran di frontend.

### 4.5 API service

Semua request HTTP ditempatkan pada layer service agar tidak tersebar di komponen UI.

Contoh pembagian:

- `datasetService`
- `studentService`
- `analysisService`
- `resultService`
- `backupService`

### 4.6 Frontend routing

Gunakan React Router untuk navigasi halaman.

Contoh route:

| Route         | Page                 |
| ------------- | -------------------- |
| `/`           | Dashboard            |
| `/students`   | Data Mahasiswa       |
| `/analysis`   | Analisis Similarity  |
| `/comparison` | Perbandingan Jawaban |
| `/research`   | Tentang Penelitian   |
| `/history`    | Riwayat Analisis     |

Route riwayat dapat menjadi halaman tambahan atau bagian dari Dashboard sesuai implementasi.

### 4.7 Frontend data flow

```mermaid
flowchart TD
    User["User Interaction"]
    Page["React Page"]
    Component["Reusable Components"]
    Context["React Context / Hooks"]
    Service["API Service"]
    API["FastAPI"]
    Response["API Response"]
    UI["Update UI"]

    User --> Page
    Page --> Component
    Page <--> Context
    Page --> Service
    Service --> API
    API --> Response
    Response --> Service
    Service --> Context
    Context --> UI
```

---

## 5. Backend Architecture

### 5.1 Overview

Backend menggunakan FastAPI dengan pendekatan modular.

Setiap modul memiliki tanggung jawab khusus agar proses analisis dapat diuji dan dikembangkan secara terpisah.

### 5.2 Backend layers

**API Layer**

Menerima request dan mengembalikan response.

Contoh:

- Dataset routes.
- Student routes.
- Analysis routes.
- Result routes.
- Backup routes.

**Service Layer**

Mengatur business logic.

Contoh:

- DatasetService.
- StudentService.
- AnalysisService.
- BackupService.

**Analysis Layer**

Menangani algoritma dan pemrosesan data.

Contoh:

- NotebookExtractor.
- PreprocessingService.
- SimilarityService.
- VisualizationService.

**Repository Layer**

Menangani operasi database melalui SQLModel.

**Storage Layer**

Menangani penyimpanan dan pembacaan file hasil analisis.

### 5.3 Backend module responsibilities

| Module                 | Responsibility                             |
| ---------------------- | ------------------------------------------ |
| `DatasetService`       | Membuat, mengambil, dan menghapus dataset  |
| `StudentService`       | Mengelola data mahasiswa                   |
| `AnalysisService`      | Mengatur lifecycle analisis                |
| `NotebookExtractor`    | Membaca notebook dan mengekstraksi jawaban |
| `PreprocessingService` | Melakukan preprocessing sesuai penelitian  |
| `SimilarityService`    | Menghitung TF-IDF dan Cosine Similarity    |
| `VisualizationService` | Membuat grafik hasil analisis              |
| `BackupService`        | Membuat dan memulihkan backup              |
| `AnalysisRepository`   | Operasi database terkait analisis          |
| `DatasetRepository`    | Operasi database terkait dataset           |
| `StudentRepository`    | Operasi database terkait mahasiswa         |

### 5.4 Dependency direction

Arah dependency yang disarankan:

```text
API Routes
    |
    v
Service Layer
    |
    +------> Repository Layer ------> SQLite
    |
    +------> Analysis Layer
    |
    +------> Storage Layer
```

Analysis Layer tidak boleh bergantung pada komponen React atau request HTTP.

Dengan demikian, proses analisis dapat diuji secara langsung menggunakan Python dan pytest.

---

## 6. Notebook Extraction Architecture

### 6.1 Input

Backend menerima beberapa file Jupyter Notebook (`.ipynb`) melalui multipart upload.

Satu dataset dapat berisi notebook A1, notebook A2, atau keduanya.

### 6.2 Notebook parsing

Gunakan `nbformat` untuk membaca struktur notebook.

Informasi yang perlu diekstraksi:

- NIM mahasiswa.
- Tipe tugas A1/A2.
- Jawaban Q1.
- Jawaban Q2.
- Jawaban Q3.
- Nama file sumber.
- Informasi validasi.

### 6.3 Answer markers

Ekstraksi jawaban menggunakan marker yang sudah ditentukan:

- `(1A) Jawaban`
- `(2A) Jawaban`
- `(3A) Jawaban`

Marker digunakan untuk menemukan bagian jawaban yang relevan.

Sel kode untuk visualisasi graf tidak digunakan sebagai dokumen jawaban.

### 6.4 Student identification

Urutan identifikasi NIM:

1. Membaca NIM dari isi notebook.
2. Jika tidak ditemukan, menggunakan nama file sebagai fallback.
3. Jika tetap tidak ditemukan, catat masalah dan lewati notebook.

### 6.5 Duplicate handling

Jika terdapat NIM dan tipe tugas yang sama dalam satu dataset:

- Gunakan notebook valid pertama.
- Notebook duplikat dicatat dalam daftar masalah.
- Notebook duplikat tidak menggantikan data yang sudah diterima.

### 6.6 Partial answer handling

- Jawaban kosong tidak menggugurkan seluruh notebook.
- Hanya pertanyaan yang memiliki jawaban valid yang diproses.
- Setiap kelompok dianalisis secara terpisah.
- Jika satu kelompok tidak memiliki dokumen yang cukup untuk membentuk pasangan, kelompok tersebut tidak menghasilkan pasangan similarity.

### 6.7 Extraction result

Hasil ekstraksi disusun menjadi struktur data terstandar sebelum masuk ke preprocessing.

Setiap dokumen jawaban setidaknya memiliki:

- `nim`
- `tipe`
- `question`
- `original_answer`
- `source_filename`

Data tersebut menjadi input untuk proses berikutnya.

---

## 7. Analysis Engine Architecture

### 7.1 Processing pipeline

Pipeline analisis harus mengikuti metode penelitian.

```mermaid
flowchart TD
    Input["Notebook Files"]
    Parse["Read Notebook with nbformat"]
    Identify["Identify NIM and A1/A2"]
    Extract["Extract Q1, Q2, Q3 Answers"]
    Validate["Validate and Handle Issues"]
    Group["Group by A1/A2 and Question"]
    Preprocess["Text Preprocessing"]
    TFIDF["TF-IDF Vectorization"]
    Cosine["Cosine Similarity"]
    Stats["Statistics and Ranking"]
    Export["Export CSV and Metadata"]
    Charts["Generate PNG Charts"]
    Save["Save Results"]

    Input --> Parse
    Parse --> Identify
    Identify --> Extract
    Extract --> Validate
    Validate --> Group
    Group --> Preprocess
    Preprocess --> TFIDF
    TFIDF --> Cosine
    Cosine --> Stats
    Stats --> Export
    Stats --> Charts
    Export --> Save
    Charts --> Save
```

### 7.2 Grouping strategy

Dokumen jawaban dipisahkan menjadi enam kelompok:

| Group | Description             |
| ----- | ----------------------- |
| A1_Q1 | Jawaban Q1 mahasiswa A1 |
| A1_Q2 | Jawaban Q2 mahasiswa A1 |
| A1_Q3 | Jawaban Q3 mahasiswa A1 |
| A2_Q1 | Jawaban Q1 mahasiswa A2 |
| A2_Q2 | Jawaban Q2 mahasiswa A2 |
| A2_Q3 | Jawaban Q3 mahasiswa A2 |

Perbandingan hanya dilakukan di dalam kelompok yang sama.

Tidak diperbolehkan:

- A1 dibandingkan dengan A2.
- Q1 dibandingkan dengan Q2.
- Q1 dibandingkan dengan Q3.
- Q2 dibandingkan dengan Q3.

### 7.3 Preprocessing configuration

Preprocessing harus mengikuti pipeline penelitian.

Custom tokenizer:

```python
import re

def custom_tokenizer(text):
    text = str(text).lower()
    pattern = r"o\s*\([^)]*\)|[a-z]+\d*|\d+"
    return re.findall(pattern, text)
```

Konfigurasi TF-IDF:

```python
vectorizer_config = {
    "tokenizer": custom_tokenizer,
    "token_pattern": None,
    "lowercase": False,
    "ngram_range": (1, 2),
    "use_idf": True,
    "smooth_idf": True,
    "sublinear_tf": False,
    "norm": "l2",
    "min_df": 1
}
```

Implementasi harus menjaga agar teks yang diproses konsisten dengan preprocessing penelitian.

Jika terdapat langkah preprocessing tambahan dalam implementasi, langkah tersebut harus diverifikasi kesesuaiannya dengan pipeline penelitian dan tidak boleh mengubah metode secara diam-diam.

### 7.4 TF-IDF

Setiap kelompok diproses secara terpisah.

Tahapan:

1. Mengambil teks jawaban hasil preprocessing.
2. Membentuk vocabulary.
3. Menghitung Term Frequency.
4. Menghitung Inverse Document Frequency.
5. Membentuk matriks TF-IDF.
6. Melakukan normalisasi L2 sesuai konfigurasi.

Gunakan `TfidfVectorizer` dari scikit-learn.

### 7.5 Cosine Similarity

Gunakan `cosine_similarity` dari scikit-learn.

Perhitungan dilakukan untuk setiap pasangan dokumen dalam kelompok yang sama.

Ketentuan:

- Self-pair tidak dimasukkan.
- Setiap pasangan unik hanya dihitung satu kali.
- Pasangan diurutkan berdasarkan similarity descending.
- Nilai similarity asli disimpan sebagai angka.
- Tidak menggunakan threshold klasifikasi.

### 7.6 Pair generation

Untuk satu kelompok dengan \(n\) dokumen, jumlah pasangan unik adalah:

\[
P = \frac{n(n-1)}{2}
\]

Untuk dataset penelitian awal:

- A1 memiliki 29 dokumen per pertanyaan.
- A2 memiliki 34 dokumen per pertanyaan.

Total pasangan:

\[
3\binom{29}{2} + 3\binom{34}{2} = 2901
\]

Jumlah ini merupakan referensi untuk dataset penelitian awal, bukan jumlah tetap untuk semua dataset.

### 7.7 Statistics

Setiap kelompok menghasilkan:

- Jumlah pasangan.
- Minimum similarity.
- Maksimum similarity.
- Rata-rata similarity.
- Median similarity.
- Standar deviasi.

Statistik dihitung dari seluruh pasangan unik dalam kelompok tersebut.

### 7.8 Ranking

Pasangan diurutkan dari nilai similarity terbesar ke terkecil.

Data ranking setidaknya memuat:

- Ranking.
- NIM pertama.
- NIM kedua.
- Tipe.
- Pertanyaan.
- Nilai similarity.
- Referensi dokumen jawaban.

Ranking digunakan untuk eksplorasi kemiripan, bukan sebagai penetapan plagiarisme.

---

## 8. Analysis Execution and Background Processing

### 8.1 Execution model

Proses analisis dijalankan sebagai background task pada backend FastAPI.

Frontend tidak menunggu seluruh proses analisis selesai dalam satu request HTTP.

Alur:

1. Frontend mengirim permintaan analisis.
2. Backend memvalidasi request.
3. Backend membuat record analisis dengan status `pending`.
4. Backend menjadwalkan proses menggunakan FastAPI BackgroundTasks.
5. Backend mengembalikan `analysis_id`.
6. Frontend melakukan polling status.
7. Backend memperbarui status dan progress.
8. Frontend menampilkan hasil setelah status `completed`.

### 8.2 Analysis lifecycle

Status yang digunakan:

| Status       | Description                  |
| ------------ | ---------------------------- |
| `pending`    | Analisis menunggu dijalankan |
| `processing` | Analisis sedang berjalan     |
| `completed`  | Analisis berhasil            |
| `failed`     | Analisis gagal atau terhenti |

### 8.3 Progress stages

Tahapan progress:

1. Membaca notebook.
2. Mengekstraksi jawaban.
3. Preprocessing.
4. TF-IDF.
5. Cosine Similarity.
6. Statistik dan ranking.
7. Visualisasi.
8. Penyimpanan hasil.

Backend menyimpan informasi tahap yang sedang berjalan dan persentase progress.

Persentase merupakan indikator kemajuan proses, bukan jaminan waktu penyelesaian.

### 8.4 Polling strategy

Frontend memanggil endpoint status secara berkala.

Contoh interval awal: 1–2 detik.

Polling dihentikan ketika status:

- `completed`
- `failed`

Interval dapat disesuaikan untuk menghindari request yang terlalu sering.

### 8.5 Important background task limitation

FastAPI BackgroundTasks berjalan di dalam proses aplikasi yang sama. Mekanisme ini cukup untuk MVP lokal, tetapi bukan sistem job queue yang durable.

Konsekuensinya:

- Jika backend berhenti ketika analisis berjalan, proses tidak otomatis dilanjutkan.
- Hasil parsial tidak dianggap sebagai analisis selesai.
- Saat startup, backend memeriksa analisis yang masih berstatus `pending` atau `processing`.
- Analisis yang tertinggal dari proses sebelumnya ditandai `failed`.
- Pengguna harus menjalankan ulang analisis secara manual.

Jika kebutuhan pemrosesan meningkat, background processing dapat dikembangkan menjadi worker terpisah atau job queue tanpa mengubah kontrak API secara besar-besaran.

---

## 9. Result Storage Architecture

### 9.1 Storage strategy

SQLite menyimpan metadata dan referensi hasil.

File hasil analisis disimpan di filesystem.

Setiap analisis memiliki direktori sendiri berdasarkan `analysis_id`.

### 9.2 Directory structure

```text
app/
└── storage/
    ├── analyses/
    │   └── {analysis_id}/
    │       ├── metadata.json
    │       ├── summary.csv
    │       ├── pair_results/
    │       │   ├── A1_Q1.csv
    │       │   ├── A1_Q2.csv
    │       │   ├── A1_Q3.csv
    │       │   ├── A2_Q1.csv
    │       │   ├── A2_Q2.csv
    │       │   └── A2_Q3.csv
    │       ├── charts/
    │       │   ├── similarity_distribution.png
    │       │   ├── average_similarity.png
    │       │   └── ...
    │       └── answers/
    │           ├── A1_Q1.json
    │           ├── A1_Q2.json
    │           ├── A1_Q3.json
    │           ├── A2_Q1.json
    │           ├── A2_Q2.json
    │           └── A2_Q3.json
    │
    ├── backups/
    └── temp/
```

Nama file visualisasi dapat disesuaikan dengan grafik yang benar-benar dihasilkan.

### 9.3 Stored result content

File hasil analisis menyimpan:

- Statistik setiap kelompok.
- Seluruh pasangan similarity.
- Ranking pasangan.
- NIM kedua mahasiswa.
- Nilai similarity.
- Jawaban asli.
- Informasi preprocessing yang diperlukan.
- Metadata proses analisis.

Notebook asli tidak disimpan secara permanen oleh aplikasi.

### 9.4 Metadata JSON

Metadata JSON dapat memuat:

- `analysis_id`
- `dataset_id`
- `dataset_name`
- `created_at`
- `completed_at`
- `status`
- `student_count`
- `file_count`
- `group_summary`
- `tfidf_config`
- `application_version`

Metadata JSON menjadi pelengkap file hasil dan bukan pengganti database utama.

### 9.5 Path management

SQLite menyimpan path relatif terhadap direktori `storage/`.

Contoh:

```text
analyses/{analysis_id}/summary.csv
analyses/{analysis_id}/charts/average_similarity.png
```

Path harus divalidasi sebelum digunakan agar request pengguna tidak dapat mengakses file di luar direktori storage.

---

## 10. Database Architecture

### 10.1 Database

Gunakan SQLite sebagai database lokal.

ORM menggunakan SQLModel, sedangkan Alembic digunakan untuk migrasi schema.

### 10.2 Main entities

Tabel utama:

- `datasets`
- `students`
- `dataset_students`
- `analyses`

### 10.3 Entity relationships

```mermaid
erDiagram
    DATASETS ||--o{ DATASET_STUDENTS : contains
    STUDENTS ||--o{ DATASET_STUDENTS : participates
    DATASETS ||--o{ ANALYSES : has

    DATASETS {
        uuid id PK
        string name
        datetime created_at
        int file_count
        int student_count
    }

    STUDENTS {
        uuid id PK
        string nim
        datetime created_at
    }

    DATASET_STUDENTS {
        uuid id PK
        uuid dataset_id FK
        uuid student_id FK
        string tipe
        boolean q1_available
        boolean q2_available
        boolean q3_available
    }

    ANALYSES {
        uuid id PK
        uuid dataset_id FK
        string status
        string result_path
        datetime created_at
        datetime completed_at
    }
```

### 10.4 Relationship rules

- Satu dataset dapat memiliki banyak mahasiswa.
- Satu mahasiswa dapat muncul pada beberapa dataset.
- Satu dataset dapat memiliki banyak riwayat analisis.
- Kombinasi dataset, NIM, dan tipe tugas harus unik dalam satu dataset.
- NIM bukan primary key global.
- Analisis menyimpan snapshot metadata dataset agar riwayat tetap dapat dibaca ketika dataset dihapus.
- Penghapusan dataset tidak menghapus riwayat analisis.

Detail struktur kolom, constraint, index, dan aturan penghapusan dijelaskan pada `Database.md`.

### 10.5 SQLite configuration

Konfigurasi yang disarankan:

- Aktifkan foreign key enforcement.
- Gunakan WAL mode.
- Atur busy timeout.
- Gunakan transaksi untuk operasi yang saling berkaitan.
- Jalankan migrasi Alembic sebelum aplikasi digunakan setelah perubahan schema.

---

## 11. REST API Architecture

### 11.1 API conventions

Base path:

```text
/api/v1
```

Format komunikasi:

- Request JSON untuk operasi data biasa.
- Multipart form untuk upload notebook.
- Response JSON untuk metadata dan hasil.
- File response untuk CSV, PNG, dan ZIP backup.

### 11.2 Dataset endpoints

| Method | Endpoint                 | Description              |
| ------ | ------------------------ | ------------------------ |
| GET    | `/datasets`              | Mengambil daftar dataset |
| POST   | `/datasets`              | Membuat dataset          |
| GET    | `/datasets/{dataset_id}` | Mengambil detail dataset |
| DELETE | `/datasets/{dataset_id}` | Menghapus dataset        |

### 11.3 Student endpoints

| Method | Endpoint                                       | Description                |
| ------ | ---------------------------------------------- | -------------------------- |
| GET    | `/datasets/{dataset_id}/students`              | Mengambil daftar mahasiswa |
| GET    | `/datasets/{dataset_id}/students/{student_id}` | Mengambil detail mahasiswa |

Search, filter, sorting, dan pagination dapat diterapkan melalui query parameters.

### 11.4 Analysis endpoints

| Method | Endpoint                         | Description                      |
| ------ | -------------------------------- | -------------------------------- |
| POST   | `/analyses/validate`             | Memvalidasi file notebook        |
| POST   | `/analyses`                      | Membuat dan menjalankan analisis |
| GET    | `/analyses`                      | Mengambil riwayat analisis       |
| GET    | `/analyses/{analysis_id}`        | Mengambil detail analisis        |
| GET    | `/analyses/{analysis_id}/status` | Mengambil status dan progress    |
| DELETE | `/analyses/{analysis_id}`        | Menghapus riwayat analisis       |

Endpoint validasi dan pembuatan analisis dapat menerima upload multipart sesuai kebutuhan alur implementasi.

### 11.5 Result endpoints

| Method | Endpoint                                                    | Description                     |
| ------ | ----------------------------------------------------------- | ------------------------------- |
| GET    | `/analyses/{analysis_id}/summary`                           | Mengambil ringkasan hasil       |
| GET    | `/analyses/{analysis_id}/groups/{group_id}/pairs`           | Mengambil ranking pasangan      |
| GET    | `/analyses/{analysis_id}/groups/{group_id}/pairs/{pair_id}` | Mengambil detail pasangan       |
| GET    | `/analyses/{analysis_id}/groups/{group_id}/answers`         | Mengambil data jawaban kelompok |
| GET    | `/analyses/{analysis_id}/charts`                            | Mengambil daftar grafik         |
| GET    | `/analyses/{analysis_id}/charts/{chart_name}`               | Mengambil grafik PNG            |
| GET    | `/analyses/{analysis_id}/exports/{export_name}`             | Mengunduh file hasil            |

`group_id` hanya menerima enam kelompok yang telah ditentukan.

### 11.6 Backup endpoints

| Method | Endpoint                        | Description             |
| ------ | ------------------------------- | ----------------------- |
| POST   | `/backups`                      | Membuat backup          |
| GET    | `/backups`                      | Mengambil daftar backup |
| GET    | `/backups/{backup_id}/download` | Mengunduh backup        |
| POST   | `/backups/restore`              | Memulihkan backup       |

Restore harus memvalidasi arsip dan mengikuti prosedur pemulihan database serta storage.

### 11.7 Example response

Contoh response status analisis:

```json
{
  "analysis_id": "example-uuid",
  "status": "processing",
  "progress": 45,
  "current_stage": "TF-IDF Vectorization",
  "message": "Sedang membentuk matriks TF-IDF"
}
```

Contoh response ringkasan:

```json
{
  "analysis_id": "example-uuid",
  "status": "completed",
  "dataset_name": "Dataset Penelitian",
  "student_count": 63,
  "group_count": 6,
  "total_pairs": 2901
}
```

Nilai pada contoh merupakan ilustrasi struktur response. Implementasi harus menggunakan nilai aktual dari hasil proses.

### 11.8 Error response

Response error menggunakan struktur konsisten.

Contoh:

```json
{
  "error": {
    "code": "INVALID_NOTEBOOK",
    "message": "Format notebook tidak valid",
    "details": null
  }
}
```

Pesan error yang ditampilkan kepada pengguna harus jelas dan tidak membocorkan detail internal yang sensitif.

---

## 12. Existing Research Data Integration

### 12.1 Objective

SimComplexity harus dapat mengeksplorasi hasil penelitian yang sudah tersedia di dalam proyek `UAS`.

Aplikasi tidak perlu menjalankan ulang seluruh notebook penelitian hanya untuk menampilkan hasil yang sudah dihasilkan.

### 12.2 Existing data sources

Sumber data yang dapat diintegrasikan meliputi:

- `hasil_cosine_similarity/`
- `hasil_eksplorasi/`
- `hasil_ekstraksi/`
- `hasil_preprocessing/`
- `hasil_tfidf/`
- `hasil_visualisasi/`
- Direktori hasil penelitian lain yang relevan.

Format sumber dapat berupa CSV, matriks, ringkasan statistik, dan gambar grafik.

### 12.3 Integration approach

Buat mekanisme adapter atau importer untuk membaca hasil penelitian yang sudah tersedia.

Tanggung jawabnya:

1. Memeriksa keberadaan file.
2. Membaca file sesuai format.
3. Memvalidasi kolom dan struktur.
4. Mengubah data ke format internal aplikasi.
5. Menampilkan data melalui service dan API.

Jangan mengubah file penelitian asli.

### 12.4 Existing data limitations

- File yang tidak ditemukan tidak boleh diasumsikan tersedia.
- Struktur CSV harus diperiksa sebelum diintegrasikan.
- Format hasil penelitian yang berbeda perlu ditangani melalui adapter.
- Data yang gagal dibaca harus menghasilkan pesan yang dapat ditelusuri.
- Hasil lama tidak boleh dicampur dengan hasil analisis baru tanpa identitas dataset dan sumber yang jelas.

### 12.5 Historical dataset

Hasil penelitian yang sudah ada dapat direpresentasikan sebagai dataset historis atau sumber hasil impor.

Metadata sumber harus membedakan hasil impor dari analisis yang baru dijalankan oleh aplikasi.

---

## 13. File Upload and Validation Architecture

### 13.1 Upload flow

```mermaid
sequenceDiagram
    actor User as Dosen
    participant UI as React
    participant API as FastAPI
    participant Validator as Validation Service
    participant Extractor as Notebook Extractor

    User->>UI: Select notebook files
    UI->>API: POST multipart files
    API->>Validator: Validate file format
    Validator->>Extractor: Parse valid notebooks
    Extractor-->>Validator: Extraction results
    Validator-->>API: Validation summary and issues
    API-->>UI: Validation response
    UI-->>User: Display summary and issues
```

### 13.2 Validation rules

- Hanya file `.ipynb` yang diterima.
- File harus dapat dibaca sebagai notebook.
- NIM harus berhasil diidentifikasi.
- Tipe A1/A2 harus dapat diidentifikasi.
- Marker jawaban diperiksa.
- Jawaban kosong dicatat.
- Duplikasi NIM dan tipe diperiksa.
- File tidak valid dilewati dengan issue report.

### 13.3 Upload security

- Validasi ekstensi dan struktur konten file.
- Batasi ukuran file sesuai konfigurasi.
- Simpan file sementara pada direktori `temp/`.
- Jangan mengeksekusi kode di dalam notebook.
- Hapus file sementara setelah proses selesai atau dibatalkan.
- Hindari penggunaan nama file langsung sebagai path penyimpanan.
- Validasi path untuk mencegah path traversal.

Notebook diperlakukan sebagai data yang dibaca, bukan program yang dijalankan.

---

## 14. Export and Visualization Architecture

### 14.1 CSV export

Backend menghasilkan CSV untuk:

- Ringkasan statistik.
- Seluruh pasangan similarity.
- Ranking pasangan.
- Data jawaban asli yang terkait.

CSV harus mempertahankan informasi identitas kelompok, NIM, dan nilai similarity.

### 14.2 PNG export

Grafik dibuat di backend menggunakan Matplotlib dan Seaborn.

Grafik disimpan di direktori hasil analisis dan disajikan melalui API.

### 14.3 Frontend display

Frontend:

- Mengambil metadata grafik.
- Menampilkan PNG.
- Menyediakan tampilan grafik lebih besar.
- Menyediakan tombol unduh.

### 14.4 Export consistency

File ekspor harus berasal dari hasil analisis yang sama dengan yang ditampilkan pada dashboard dan halaman perbandingan.

Jangan menghitung ulang nilai similarity secara terpisah hanya untuk membuat file ekspor.

---

## 15. Backup and Restore Architecture

### 15.1 Backup content

Backup mencakup:

- Database SQLite.
- Direktori hasil analisis.
- Metadata dan file pendukung yang diperlukan.

File backup dikemas dalam ZIP.

Notebook asli yang diunggah tidak termasuk karena tidak disimpan secara permanen oleh aplikasi.

### 15.2 Backup process

1. Memulai proses backup.
2. Memastikan database berada pada kondisi konsisten.
3. Mengambil salinan database.
4. Mengumpulkan direktori hasil analisis.
5. Membuat arsip ZIP.
6. Menyimpan arsip pada `storage/backups/`.
7. Mengembalikan informasi backup kepada frontend.

### 15.3 Restore process

1. Pengguna memilih arsip backup.
2. Backend memvalidasi file ZIP.
3. Backend memeriksa struktur arsip.
4. Backend memvalidasi database dan file pendukung.
5. Backend membuat salinan kondisi saat ini sebagai langkah pengamanan.
6. Backend memulihkan database dan storage.
7. Backend memverifikasi hasil pemulihan.

Restore harus dilakukan ketika tidak ada analisis yang sedang berjalan. Jika perlu, aplikasi meminta restart setelah proses pemulihan.

---

## 16. Application Runtime

### 16.1 Development mode

Satu perintah pada root proyek menjalankan frontend dan backend secara bersamaan.

Gunakan `concurrently`.

Contoh:

```bash
npm run dev
```

Secara konseptual perintah tersebut menjalankan:

- Vite development server.
- FastAPI development server.

Vite menggunakan proxy `/api` menuju FastAPI agar frontend dapat berkomunikasi dengan backend.

### 16.2 Production-like local mode

Untuk menjalankan aplikasi dalam mode normal:

1. Build frontend menggunakan Vite.
2. FastAPI menyajikan file hasil build frontend.
3. API tetap tersedia pada prefix `/api/v1`.
4. Browser mengakses aplikasi melalui satu alamat lokal.

Mode ini tetap merupakan aplikasi lokal dan bukan deployment publik.

### 16.3 Runtime configuration

Konfigurasi aplikasi disimpan melalui `.env`.

Contoh `.env.example`:

```env
APP_NAME=SimComplexity
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000

DATABASE_URL=sqlite:///./simcomplexity.db

STORAGE_DIR=../storage
MAX_UPLOAD_SIZE_MB=50

FRONTEND_DEV_URL=http://localhost:5173
```

Nilai konfigurasi dapat disesuaikan dengan lokasi folder dan kebutuhan implementasi.

File `.env` tidak dimasukkan ke Git.

---

## 17. Failure Handling and Recovery

### 17.1 Failure scenarios

| Scenario                | Handling                                             |
| ----------------------- | ---------------------------------------------------- |
| Notebook tidak valid    | Catat issue dan lewati file                          |
| NIM tidak ditemukan     | Gunakan fallback nama file, jika gagal lewati        |
| Jawaban kosong          | Lewati jawaban tersebut                              |
| File duplikat           | Gunakan notebook valid pertama                       |
| Tidak cukup dokumen     | Kelompok tidak menghasilkan pasangan                 |
| Proses similarity gagal | Tandai analisis failed                               |
| Backend berhenti        | Tandai proses tertinggal sebagai failed saat startup |
| File hasil hilang       | Tampilkan error dan catat log                        |
| Database terkunci       | Gunakan busy timeout dan tangani kegagalan transaksi |
| Backup tidak valid      | Tolak proses restore                                 |

### 17.2 Analysis recovery

Analisis yang gagal tidak dilanjutkan dari checkpoint pada MVP.

Pengguna dapat:

- Melihat pesan kegagalan.
- Memeriksa issue yang tersedia.
- Menjalankan ulang analisis.

### 17.3 Logging

Backend mencatat:

- Waktu proses.
- Analysis ID.
- Tahap pemrosesan.
- Error code.
- Detail exception untuk debugging.

Jangan mencatat informasi sensitif yang tidak diperlukan.

---

## 18. Security and Local Data Management

Walaupun aplikasi berjalan lokal, keamanan data tetap diperlukan.

Ketentuan:

- Backend secara default hanya bind ke `127.0.0.1`.
- Tidak ada login pada MVP.
- Jangan membuka backend ke jaringan publik tanpa kebutuhan dan pengamanan tambahan.
- Validasi seluruh input API.
- Batasi ukuran upload.
- Jangan mengeksekusi kode notebook.
- Validasi path file.
- Batasi akses file hasil melalui API.
- Jangan mengembalikan absolute filesystem path ke frontend.
- Simpan data sesuai kebutuhan aplikasi.
- Penghapusan riwayat analisis harus menghapus metadata dan folder hasilnya.

Jika aplikasi nantinya diakses melalui jaringan, perlu ditambahkan autentikasi, otorisasi, dan perlindungan akses yang sesuai.

---

## 19. Testing Strategy

### 19.1 Backend testing

Gunakan pytest.

Area pengujian:

- Notebook extraction.
- Identifikasi NIM.
- Identifikasi tipe A1/A2.
- Ekstraksi marker Q1/Q2/Q3.
- Duplicate handling.
- Empty answer handling.
- Preprocessing.
- TF-IDF configuration.
- Cosine Similarity.
- Pair generation.
- Statistics.
- Ranking.
- Storage.
- Database operations.
- API endpoints.
- Backup and restore.

### 19.2 Frontend testing

Gunakan Vitest dan React Testing Library.

Area pengujian:

- Rendering halaman.
- Navigasi.
- Upload UI.
- Validation summary.
- Progress state.
- Dashboard.
- Filter dan sorting.
- Pemilihan kelompok A1/A2 dan Q1/Q2/Q3.
- Detail perbandingan.
- Error dan empty state.

### 19.3 Integration testing

Pengujian integrasi mencakup:

1. Upload beberapa notebook.
2. Validasi file.
3. Ekstraksi jawaban.
4. Pembuatan dataset.
5. Eksekusi analisis.
6. Penyimpanan hasil.
7. Pengambilan ringkasan.
8. Pembukaan ranking.
9. Pembukaan detail pasangan.
10. Pengunduhan CSV dan PNG.
11. Penghapusan analisis.

### 19.4 Research consistency testing

Hasil aplikasi perlu dibandingkan dengan hasil pipeline penelitian yang sudah tersedia.

Periksa:

- Jumlah dokumen per kelompok.
- Konfigurasi tokenizer.
- Konfigurasi TF-IDF.
- Jumlah pasangan unik.
- Nilai statistik.
- Nilai similarity.
- Urutan ranking.

Tujuannya memastikan implementasi aplikasi tidak mengubah metode penelitian.

---

## 20. Performance Considerations

### 20.1 Pair computation

Jumlah pasangan bertambah secara kuadratik terhadap jumlah dokumen.

Untuk kelompok berisi \(n\) dokumen:

\[
P = \frac{n(n-1)}{2}
\]

Karena itu:

- Perhitungan dilakukan di backend.
- Hindari mengirim matriks similarity lengkap ke frontend jika tidak diperlukan.
- Ranking dapat menggunakan pagination.
- Detail jawaban diambil ketika pasangan dipilih.
- File hasil disimpan agar tidak perlu menghitung ulang setiap halaman dibuka.

### 20.2 Frontend performance

- Gunakan pagination untuk tabel besar.
- Hindari rendering seluruh jawaban sekaligus.
- Gunakan lazy loading untuk grafik jika diperlukan.
- Pisahkan komponen berdasarkan fitur.
- Hindari request berulang yang tidak diperlukan.

### 20.3 Storage performance

- Simpan hasil berdasarkan analysis ID.
- Gunakan path relatif.
- Hindari menyimpan matriks besar sebagai kolom SQLite.
- Simpan file hasil dalam format yang sesuai.

---

## 21. Architectural Trade-offs and Future Improvements

### 21.1 Current MVP decisions

| Decision                | Reason                                     |
| ----------------------- | ------------------------------------------ |
| FastAPI BackgroundTasks | Sederhana untuk aplikasi lokal             |
| SQLite                  | Tidak membutuhkan database server terpisah |
| Local filesystem        | Mudah dikelola dan di-backup               |
| REST API                | Kontrak komunikasi sederhana               |
| Polling                 | Implementasi progress lebih sederhana      |
| No authentication       | Penggunaan lokal oleh satu dosen           |
| CSV and PNG             | Format hasil mudah dibaca dan dibagikan    |

### 21.2 Known limitations

- BackgroundTasks tidak menjamin pekerjaan tetap berjalan setelah backend berhenti.
- SQLite memiliki keterbatasan untuk konkurensi tulis tinggi.
- Polling menghasilkan request berkala.
- Local filesystem membutuhkan mekanisme backup.
- Tidak ada autentikasi pada MVP.

### 21.3 Future improvements

Jika aplikasi berkembang, beberapa peningkatan yang dapat dipertimbangkan:

- Worker terpisah untuk analisis.
- Job queue untuk pemrosesan yang lebih tahan terhadap restart.
- WebSocket atau Server-Sent Events untuk progress real-time.
- Database server jika penggunaan menjadi multi-user.
- Authentication dan role-based access.
- Monitoring dan logging yang lebih lengkap.
- Pengelolaan dataset dan storage dalam skala lebih besar.

Peningkatan tersebut bukan persyaratan MVP.

---

## 22. Architecture Acceptance Criteria

Arsitektur dianggap memenuhi kebutuhan apabila:

1. Frontend dan backend berjalan secara terpisah tetapi berada dalam satu monorepo.
2. Frontend menggunakan React, TypeScript, dan Vite.
3. Backend menggunakan FastAPI dan Python.
4. Komunikasi menggunakan REST API.
5. Notebook diproses menggunakan nbformat tanpa mengeksekusi kode notebook.
6. Ekstraksi mengikuti marker jawaban penelitian.
7. Preprocessing dan konfigurasi TF-IDF konsisten dengan penelitian.
8. Similarity dihitung dalam enam kelompok terpisah.
9. Self-pair dan pasangan duplikat tidak dimasukkan.
10. Proses analisis berjalan melalui background task.
11. Frontend dapat memantau status melalui polling.
12. SQLite menyimpan metadata dan riwayat analisis.
13. File hasil disimpan di direktori berdasarkan analysis ID.
14. Riwayat analisis tetap tersedia ketika dataset dihapus.
15. Penghapusan analisis menghapus metadata dan folder hasil.
16. Backup mencakup database dan storage.
17. Aplikasi dapat dijalankan melalui satu perintah pada mode development.
18. Aplikasi dapat dijalankan dengan frontend build yang disajikan FastAPI.
19. Notebook dan direktori hasil penelitian asli tidak dimodifikasi.
20. Backend dan frontend memiliki pengujian otomatis.

---

## 23. Related Documents

- `PRD.md` — Product requirements dan ruang lingkup aplikasi.
- `DESIGN.md` — Struktur halaman dan interaksi UI/UX.
- `DesignSystem.md` — Design tokens dan spesifikasi komponen visual.
- `Database.md` — Struktur database, relasi, constraint, dan aturan penghapusan.
- `UML.md` — Diagram use case, activity, sequence, class, component, dan deployment.

Architecture ini menjadi acuan implementasi teknis SimComplexity. Perubahan pada struktur modul, API, proses analisis, atau penyimpanan harus tetap konsisten dengan PRD, Database, dan UML.
