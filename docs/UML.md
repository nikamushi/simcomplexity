# UML — SimComplexity

## 1. Pendahuluan

Dokumen ini menjelaskan pemodelan sistem SimComplexity menggunakan Unified Modeling Language (UML). Diagram digunakan untuk menggambarkan interaksi pengguna dengan sistem, alur proses analisis, komunikasi antarkomponen, struktur kelas, serta arsitektur deployment.

SimComplexity merupakan aplikasi web lokal yang digunakan dosen untuk mengeksplorasi hasil penelitian dan menganalisis kemiripan jawaban mahasiswa menggunakan TF-IDF dan Cosine Similarity.

### 1.1 Aktor Sistem

| Aktor | Deskripsi                                                                                                                      |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ |
| Dosen | Pengguna utama yang mengelola dataset, mengunggah notebook, menjalankan analisis, mengeksplorasi hasil, dan mengunduh laporan. |

### 1.2 Teknologi Pendukung

- Frontend: React, TypeScript, Vite, dan Tailwind CSS.
- Backend: Python dan FastAPI.
- Pemrosesan data: Pandas dan NumPy.
- Ekstraksi notebook: nbformat.
- Analisis teks: scikit-learn.
- Visualisasi: Matplotlib dan Seaborn.
- Database: SQLite dengan SQLModel.
- Migrasi database: Alembic.
- Penyimpanan: sistem file lokal.

---

## 2. Use Case Diagram

### 2.1 Tujuan

Use Case Diagram menggambarkan fungsi utama yang dapat dilakukan dosen melalui aplikasi SimComplexity.

### 2.2 Diagram

```mermaid
flowchart LR
    D[Dosen]

    subgraph SIM["Sistem SimComplexity"]
        UC1([Mengelola Dataset])
        UC2([Mengunggah Notebook])
        UC3([Memvalidasi Notebook])
        UC4([Menjalankan Analisis])
        UC5([Melihat Dashboard])
        UC6([Mengeksplorasi Similarity])
        UC7([Membandingkan Jawaban])
        UC8([Mengunduh Laporan])
        UC9([Melihat Riwayat Analisis])
        UC10([Menghapus Dataset])
        UC11([Menghapus Analisis])
        UC12([Backup dan Restore Data])
    end

    D --> UC1
    D --> UC2
    D --> UC4
    D --> UC5
    D --> UC6
    D --> UC7
    D --> UC8
    D --> UC9
    D --> UC10
    D --> UC11
    D --> UC12

    UC2 -.->|include| UC3
    UC4 -.->|include| UC3
    UC5 -.->|include| UC9
    UC6 -.->|extend| UC5
    UC7 -.->|extend| UC5
    UC8 -.->|extend| UC5
```

### 2.3 Penjelasan

Dosen merupakan satu-satunya aktor utama dalam sistem. Dosen dapat mengunggah notebook mahasiswa, mengelola dataset, menjalankan analisis, dan mengeksplorasi hasil.

Validasi notebook dilakukan sebagai bagian dari proses unggah maupun sebelum analisis dijalankan. Sistem juga menyediakan pengelolaan riwayat analisis, penghapusan dataset atau analisis, serta backup dan restore data.

---

## 3. Activity Diagram

### 3.1 Activity Diagram Proses Analisis

**Tujuan:** Menggambarkan alur utama analisis kemiripan jawaban mahasiswa, mulai dari pemilihan dataset hingga hasil analisis tersedia.

```mermaid
flowchart TD
    A([Mulai]) --> B{Sumber Dataset?}

    B -->|Dataset Existing| C[Pilih Dataset]
    B -->|Notebook Baru| D[Upload File IPYNB]

    C --> E[Validasi Dataset dan File Hasil]
    D --> F[Validasi Notebook]

    E --> G[Tampilkan Ringkasan Dataset]
    F --> H{Notebook Valid?}

    H -->|Tidak| I[Catat Daftar Masalah]
    I --> J[Lewati File atau Jawaban Bermasalah]
    J --> K{Masih Ada Data Valid?}

    H -->|Ya| K
    K -->|Tidak| L[Tampilkan Pesan Tidak Ada Data Valid]
    L --> Z([Selesai])

    K -->|Ya| M[Simpan atau Perbarui Dataset]
    M --> G

    G --> N[Dosen Memeriksa Ringkasan Dataset]
    N --> O[Dosen Menjalankan Analisis]
    O --> P[Buat Record Analisis: Pending]
    P --> Q[Proses Analisis: Processing]

    Q --> R[Ekstraksi Jawaban Notebook]
    R --> S[Preprocessing Teks]
    S --> T[Ekstraksi Fitur TF-IDF]
    T --> U[Perhitungan Cosine Similarity]
    U --> V[Statistik dan Ranking Pasangan]
    V --> W[Generate Grafik dan File CSV]
    W --> X[Simpan Hasil dan Metadata]

    X --> Y[Status: Completed]
    Y --> AA[Tampilkan Dashboard Hasil]
    AA --> Z

    Q --> AB{Terjadi Kesalahan?}
    AB -->|Ya| AC[Simpan Pesan Error]
    AC --> AD[Status: Failed]
    AD --> AE[Dosen Dapat Menjalankan Ulang]
    AE --> O
```

### 3.2 Activity Diagram Upload dan Validasi Notebook

**Tujuan:** Menjelaskan proses pemeriksaan file notebook sebelum digunakan dalam analisis.

```mermaid
flowchart TD
    A([Mulai]) --> B[Dosen Memilih Beberapa File IPYNB]
    B --> C[Backend Menerima File]
    C --> D[Identifikasi Tipe A1 atau A2]
    D --> E[Baca Struktur Notebook]
    E --> F[Ekstraksi NIM Mahasiswa]
    F --> G{NIM Ditemukan?}

    G -->|Tidak| H[Coba Ambil NIM dari Nama File]
    H --> I{NIM Tersedia?}
    I -->|Tidak| J[Catat Masalah dan Lewati File]
    I -->|Ya| K[Periksa Duplikasi NIM dan Tipe]
    G -->|Ya| K

    K --> L{Duplikat?}
    L -->|Ya| M[Catat Duplikasi dan Lewati File]
    L -->|Tidak| N[Identifikasi Marker Jawaban]

    N --> O[Ekstrak Q1, Q2, dan Q3]
    O --> P[Periksa Kelengkapan Jawaban]
    P --> Q[Simpan Jawaban Valid]
    Q --> R{Masih Ada File?}

    R -->|Ya| D
    R -->|Tidak| S[Hitung Ringkasan Dataset]
    S --> T[Tampilkan Jumlah File, Mahasiswa, Tipe, dan Masalah]
    T --> U([Selesai])

    J --> R
    M --> R
```

### 3.3 Activity Diagram Eksplorasi Hasil

**Tujuan:** Menggambarkan proses dosen membuka hasil analisis dan mengeksplorasi pasangan jawaban.

```mermaid
flowchart TD
    A([Mulai]) --> B[Dosen Membuka Dataset]
    B --> C[Validasi Ketersediaan File Hasil]
    C --> D{Hasil Tersedia?}

    D -->|Tidak| E[Tampilkan Informasi Hasil Tidak Tersedia]
    E --> Z([Selesai])

    D -->|Ya| F[Tampilkan Ringkasan Dataset]
    F --> G[Dosen Memilih Riwayat Analisis]
    G --> H[Tampilkan Dashboard]
    H --> I[Dosen Memilih Tipe A1 atau A2]
    I --> J[Dosen Memilih Pertanyaan Q1, Q2, atau Q3]
    J --> K[Tampilkan Ranking Pasangan]
    K --> L[Dosen Memilih Pasangan]
    L --> M[Tampilkan NIM, Nilai Similarity, dan Jawaban Asli]
    M --> N{Aksi Berikutnya?}

    N -->|Bandingkan Jawaban| O[Tampilkan Dua Jawaban Berdampingan]
    N -->|Unduh Hasil| P[Generate atau Unduh CSV/PNG]
    N -->|Kembali| H

    O --> N
    P --> N
```

### 3.4 Activity Diagram Penghapusan Dataset

**Tujuan:** Menjelaskan penghapusan dataset tanpa menghilangkan riwayat analisis yang sudah tersimpan.

```mermaid
flowchart TD
    A([Mulai]) --> B[Dosen Memilih Dataset]
    B --> C[Pilih Hapus Dataset]
    C --> D[Konfirmasi Penghapusan]
    D --> E{Dikonfirmasi?}

    E -->|Tidak| F[Kembali ke Daftar Dataset]
    E -->|Ya| G[Hapus Relasi Dataset dan Mahasiswa]
    G --> H[Set analyses.dataset_id Menjadi NULL]
    H --> I[Hapus Record Dataset]
    I --> J[Riwayat Analisis dan File Hasil Tetap Disimpan]
    J --> K[Tampilkan Notifikasi Berhasil]
    K --> L([Selesai])
```

### 3.5 Activity Diagram Penghapusan Analisis

**Tujuan:** Menggambarkan proses penghapusan satu riwayat analisis beserta seluruh file hasilnya.

```mermaid
flowchart TD
    A([Mulai]) --> B[Dosen Memilih Riwayat Analisis]
    B --> C[Pilih Hapus Analisis]
    C --> D[Konfirmasi Penghapusan]
    D --> E{Dikonfirmasi?}

    E -->|Tidak| F[Kembali ke Riwayat Analisis]
    E -->|Ya| G[Hapus File Hasil Analisis]
    G --> H[Hapus Metadata Analisis dari SQLite]
    H --> I[Tampilkan Notifikasi Berhasil]
    I --> J([Selesai])
```

### 3.6 Activity Diagram Backup dan Restore

**Tujuan:** Menggambarkan proses pencadangan dan pemulihan database serta file hasil analisis.

```mermaid
flowchart TD
    A([Mulai]) --> B{Pilih Operasi}

    B -->|Backup| C[Ambil Database SQLite]
    C --> D[Ambil Folder Storage]
    D --> E[Gabungkan ke ZIP]
    E --> F[Berikan File Backup kepada Dosen]
    F --> Z([Selesai])

    B -->|Restore| G[Dosen Memilih File ZIP]
    G --> H[Validasi Struktur dan Isi ZIP]
    H --> I{Backup Valid?}

    I -->|Tidak| J[Tampilkan Pesan Error]
    J --> Z

    I -->|Ya| K[Backup Kondisi Saat Ini]
    K --> L[Pulihkan Database dan Storage]
    L --> M[Validasi Hasil Restore]
    M --> N[Tampilkan Notifikasi]
    N --> Z
```

---

## 4. Sequence Diagram

### 4.1 Sequence Diagram Proses Analisis Notebook

**Tujuan:** Menjelaskan komunikasi antara frontend, backend, service pemrosesan, database, dan penyimpanan file selama proses analisis.

```mermaid
sequenceDiagram
    actor D as Dosen
    participant FE as React Frontend
    participant API as FastAPI
    participant AS as AnalysisService
    participant NE as NotebookExtractor
    participant PS as PreprocessingService
    participant SS as SimilarityService
    participant VS as VisualizationService
    participant DB as SQLite
    participant FS as Local Storage

    D->>FE: Upload notebook dan konfirmasi analisis
    FE->>API: POST /api/analyses
    API->>AS: Buat analysis task
    AS->>DB: Simpan status pending
    DB-->>AS: Analysis ID
    AS-->>API: Analysis ID
    API-->>FE: 202 Accepted + Analysis ID

    Note over AS,FS: Pemrosesan berjalan melalui BackgroundTasks

    AS->>DB: Update status processing

    loop Setiap notebook
        AS->>NE: Ekstrak notebook
        NE-->>AS: NIM, tipe, dan jawaban

        alt Notebook valid
            AS->>DB: Simpan atau perbarui data mahasiswa
        else Duplikat atau bermasalah
            AS->>DB: Catat masalah validasi
        end
    end

    AS->>PS: Preprocessing jawaban valid
    PS-->>AS: Token dan teks hasil preprocessing

    AS->>SS: Hitung TF-IDF dan Cosine Similarity
    SS-->>AS: Matriks dan pasangan similarity

    AS->>SS: Hitung statistik dan ranking
    SS-->>AS: Ringkasan dan ranking

    AS->>VS: Generate grafik
    VS-->>AS: File PNG

    AS->>FS: Simpan CSV, PNG, dan metadata JSON
    AS->>DB: Simpan metadata dan status completed

    loop Polling status
        FE->>API: GET /api/analyses/{id}
        API->>DB: Baca status dan progress
        DB-->>API: Status analisis
        API-->>FE: Status dan progress
    end

    FE-->>D: Tampilkan dashboard hasil

    opt Terjadi kesalahan
        AS->>DB: Simpan error dan status failed
        FE->>API: GET /api/analyses/{id}
        API-->>FE: Status failed dan pesan error
        FE-->>D: Tampilkan informasi kegagalan
    end
```

### 4.2 Sequence Diagram Detail Pasangan Similarity

**Tujuan:** Menggambarkan proses pengambilan detail dua jawaban mahasiswa ketika dosen memilih salah satu pasangan pada tabel ranking.

```mermaid
sequenceDiagram
    actor D as Dosen
    participant FE as React Frontend
    participant API as FastAPI
    participant AS as AnalysisService
    participant FS as Local Storage

    D->>FE: Pilih pasangan pada tabel ranking
    FE->>API: GET /api/analyses/{id}/pairs/{pair_id}
    API->>AS: Ambil detail pasangan
    AS->>FS: Baca data hasil analisis
    FS-->>AS: Data similarity dan jawaban asli
    AS-->>API: NIM A, NIM B, similarity, jawaban A dan B
    API-->>FE: Detail pasangan dalam JSON
    FE-->>D: Tampilkan dua jawaban dan nilai similarity
```

---

## 5. Class Diagram

### 5.1 Tujuan

Class Diagram menggambarkan struktur objek utama dan service yang digunakan dalam backend SimComplexity.

Diagram dibagi menjadi dua kelompok:

1. Entitas domain yang merepresentasikan data aplikasi.
2. Service yang bertanggung jawab menjalankan proses bisnis dan analisis.

### 5.2 Diagram

```mermaid
classDiagram
    class Dataset {
        +UUID id
        +String name
        +String description
        +DateTime created_at
        +DateTime updated_at
    }

    class Student {
        +UUID id
        +String nim
        +DateTime created_at
    }

    class DatasetStudent {
        +UUID id
        +UUID dataset_id
        +UUID student_id
        +String nim
        +String tipe
        +Boolean has_q1
        +Boolean has_q2
        +Boolean has_q3
        +String filename
    }

    class Analysis {
        +UUID id
        +UUID dataset_id
        +String status
        +Integer progress
        +String current_stage
        +String error_message
        +String result_path
        +JSON metadata
        +DateTime created_at
        +DateTime completed_at
    }

    class DatasetService {
        +create_dataset()
        +get_datasets()
        +get_dataset_detail()
        +delete_dataset()
    }

    class StudentService {
        +get_students()
        +get_student_detail()
        +save_student()
        +validate_duplicate()
    }

    class AnalysisService {
        +create_analysis()
        +run_analysis()
        +get_analysis_status()
        +get_analysis_history()
        +get_pair_detail()
        +delete_analysis()
    }

    class NotebookExtractor {
        +read_notebook()
        +extract_nim()
        +detect_type()
        +extract_answers()
        +validate_notebook()
    }

    class PreprocessingService {
        +clean_text()
        +custom_tokenizer()
        +preprocess_answers()
    }

    class SimilarityService {
        +build_tfidf()
        +calculate_cosine_similarity()
        +generate_pairs()
        +calculate_statistics()
        +generate_ranking()
    }

    class VisualizationService {
        +generate_similarity_chart()
        +generate_distribution_chart()
        +export_csv()
    }

    class BackupService {
        +create_backup()
        +validate_backup()
        +restore_backup()
    }

    Dataset "1" --> "0..*" DatasetStudent : memiliki
    Student "1" --> "0..*" DatasetStudent : terdaftar
    Dataset "0..1" --> "0..*" Analysis : sumber analisis

    DatasetService --> Dataset
    DatasetService --> DatasetStudent
    StudentService --> Student
    StudentService --> DatasetStudent

    AnalysisService --> Analysis
    AnalysisService --> NotebookExtractor
    AnalysisService --> PreprocessingService
    AnalysisService --> SimilarityService
    AnalysisService --> VisualizationService

    BackupService --> Dataset
    BackupService --> Analysis
```

### 5.3 Penjelasan

**Entitas domain:**

- `Dataset`: menyimpan informasi dataset yang dianalisis.
- `Student`: menyimpan identitas mahasiswa.
- `DatasetStudent`: menghubungkan mahasiswa dengan dataset dan menyimpan informasi tipe notebook serta ketersediaan jawaban.
- `Analysis`: menyimpan status proses analisis, progress, metadata, dan lokasi hasil.

**Service backend:**

- `DatasetService`: mengelola dataset.
- `StudentService`: mengelola data mahasiswa dan pemeriksaan duplikasi.
- `AnalysisService`: mengatur siklus hidup analisis.
- `NotebookExtractor`: membaca notebook dan mengambil jawaban.
- `PreprocessingService`: membersihkan dan memproses teks.
- `SimilarityService`: menjalankan TF-IDF, Cosine Similarity, statistik, dan ranking.
- `VisualizationService`: menghasilkan grafik dan file CSV.
- `BackupService`: mengelola pencadangan dan pemulihan data.

Detail tipe kolom, relasi foreign key, dan constraint database dijelaskan lebih lanjut pada `Database.md`.

---

## 6. Component Diagram

### 6.1 Tujuan

Component Diagram menggambarkan pembagian sistem berdasarkan tanggung jawab dan hubungan antarbagian aplikasi.

### 6.2 Diagram

```mermaid
flowchart TB
    USER[Dosen]

    subgraph FRONTEND["Frontend Layer"]
        UI[React Application]
        PAGE[Pages dan Components]
        STATE[Context dan Custom Hooks]
        API_CLIENT[API Client]
    end

    subgraph BACKEND["Backend Layer"]
        REST[FastAPI REST API]

        subgraph SERVICES["Service Layer"]
            DS[DatasetService]
            ST[StudentService]
            AS[AnalysisService]
            BS[BackupService]
        end

        subgraph ENGINE["Analysis Engine"]
            NE[NotebookExtractor]
            PP[PreprocessingService]
            SI[SimilarityService]
            VS[VisualizationService]
        end
    end

    subgraph PERSISTENCE["Persistence Layer"]
        DB[(SQLite Database)]
        STORAGE[(Local File Storage)]
    end

    USER --> UI
    UI --> PAGE
    PAGE --> STATE
    STATE --> API_CLIENT

    API_CLIENT -->|HTTP JSON / Multipart| REST

    REST --> DS
    REST --> ST
    REST --> AS
    REST --> BS

    AS --> NE
    AS --> PP
    AS --> SI
    AS --> VS

    DS --> DB
    ST --> DB
    AS --> DB
    AS --> STORAGE
    VS --> STORAGE
    BS --> DB
    BS --> STORAGE
```

### 6.3 Penjelasan

Sistem terdiri dari empat lapisan utama:

1. **Frontend Layer:** Menampilkan halaman dashboard, data mahasiswa, analisis similarity, perbandingan jawaban, dan informasi penelitian.
2. **Backend Layer:** Menyediakan REST API melalui FastAPI serta service untuk mengelola proses bisnis.
3. **Analysis Engine:** Menangani ekstraksi notebook, preprocessing, TF-IDF, Cosine Similarity, statistik, ranking, dan visualisasi.
4. **Persistence Layer:** Menyimpan metadata pada SQLite dan file hasil pada penyimpanan lokal.

Frontend berkomunikasi dengan backend menggunakan REST API. Pada mode pengembangan, Vite meneruskan request `/api` ke FastAPI. Pada mode normal, frontend hasil build disajikan oleh FastAPI.

---

## 7. Deployment Diagram

### 7.1 Tujuan

Deployment Diagram menggambarkan bagaimana SimComplexity dijalankan pada komputer lokal dosen.

### 7.2 Diagram

```mermaid
flowchart TB
    subgraph DEVICE["Komputer Lokal Dosen"]
        subgraph CLIENT["Client Environment"]
            BROWSER["Web Browser"]
        end

        subgraph APP["SimComplexity Application"]
            FRONTEND["React Build / Vite Dev Server"]
            BACKEND["FastAPI Backend"]
            PYTHON["Python Analysis Engine"]
        end

        subgraph DATA["Local Data Storage"]
            SQLITE[("SQLite Database")]
            FILES[("Storage Folder")]
            BACKUP[("Backup ZIP")]
        end
    end

    BROWSER -->|HTTP| FRONTEND
    FRONTEND -->|REST API| BACKEND
    BACKEND --> PYTHON
    BACKEND --> SQLITE
    PYTHON --> FILES
    BACKEND --> FILES
    BACKEND --> BACKUP
```

### 7.3 Penjelasan

SimComplexity berjalan pada satu komputer lokal tanpa memerlukan server cloud atau layanan eksternal.

Terdapat dua mode penggunaan:

**Mode Development**

- Vite menjalankan frontend.
- FastAPI menjalankan backend.
- Perintah `npm run dev` menjalankan keduanya secara bersamaan menggunakan `concurrently`.
- Request API diteruskan melalui proxy Vite.

**Mode Normal**

- Frontend dibangun menjadi file statis.
- FastAPI menyajikan frontend hasil build.
- Backend menangani REST API dan pemrosesan analisis.
- SQLite menyimpan metadata.
- Folder storage menyimpan hasil analisis.

Pemrosesan analisis menggunakan FastAPI BackgroundTasks yang berjalan dalam proses backend. Mekanisme ini tidak bersifat durable. Jika aplikasi berhenti saat analisis berlangsung, proses tidak dapat dilanjutkan otomatis. Status analisis yang masih `pending` atau `processing` ditandai `failed` ketika aplikasi dijalankan kembali.

---

## 8. State Diagram Analisis

### 8.1 Tujuan

State Diagram menjelaskan perubahan status suatu proses analisis sejak dibuat hingga selesai atau gagal.

### 8.2 Diagram

```mermaid
stateDiagram-v2
    [*] --> Pending

    Pending --> Processing: Analisis dimulai
    Processing --> Completed: Seluruh tahap berhasil
    Processing --> Failed: Terjadi kesalahan

    Failed --> Pending: Dosen menjalankan ulang
    Completed --> [*]

    note right of Processing
        Ekstraksi
        Preprocessing
        TF-IDF
        Cosine Similarity
        Statistik dan Ranking
        Visualisasi dan Export
    end note

    note right of Failed
        Pesan error disimpan.
        Hasil yang belum selesai
        tidak dianggap sebagai hasil final.
    end note
```

### 8.3 Penjelasan

Status analisis terdiri dari:

| Status       | Deskripsi                                                  |
| ------------ | ---------------------------------------------------------- |
| `pending`    | Analisis telah dibuat tetapi belum diproses.               |
| `processing` | Backend sedang menjalankan tahapan analisis.               |
| `completed`  | Seluruh proses berhasil dan hasil tersedia.                |
| `failed`     | Proses mengalami kesalahan dan membutuhkan tindakan ulang. |

Dosen dapat menjalankan ulang analisis yang berstatus `failed`. Analisis yang sudah `completed` dapat dibuka kembali melalui riwayat analisis.

---

## 9. Aturan dan Batasan Pemodelan

Beberapa aturan berikut harus dipertahankan dalam implementasi SimComplexity:

1. Setiap analisis menggunakan satu dataset.
2. Notebook mahasiswa diklasifikasikan menjadi A1 atau A2 berdasarkan nama file atau folder.
3. Jawaban diekstrak berdasarkan marker `(1A) Jawaban`, `(2A) Jawaban`, dan `(3A) Jawaban`.
4. Sel notebook yang hanya berisi visualisasi graf tidak digunakan sebagai dokumen jawaban.
5. Perbandingan hanya dilakukan dalam kelompok yang sama: A1_Q1, A1_Q2, A1_Q3, A2_Q1, A2_Q2, atau A2_Q3.
6. Setiap pasangan mahasiswa dihitung satu kali dan tidak dibandingkan dengan dirinya sendiri.
7. Notebook atau jawaban bermasalah dilewati sesuai tingkat masalahnya, sementara data valid tetap diproses.
8. Penghapusan dataset tidak menghapus riwayat analisis dan file hasilnya.
9. Penghapusan analisis menghapus metadata analisis dan direktori hasil terkait.
10. Hasil similarity merupakan ukuran kemiripan teks, bukan bukti kebenaran jawaban atau plagiarisme.

---

## 10. Glosarium

| Istilah           | Keterangan                                                                             |
| ----------------- | -------------------------------------------------------------------------------------- |
| Dataset           | Kumpulan notebook mahasiswa yang digunakan dalam satu konteks analisis.                |
| A1                | Tipe jawaban menggunakan pendekatan Brute Force.                                       |
| A2                | Tipe jawaban menggunakan pendekatan Greedy.                                            |
| NIM               | Nomor Induk Mahasiswa sebagai identitas mahasiswa.                                     |
| Notebook          | File Jupyter Notebook dengan ekstensi `.ipynb`.                                        |
| Marker Jawaban    | Penanda untuk mengidentifikasi bagian jawaban mahasiswa.                               |
| Preprocessing     | Proses pembersihan dan persiapan teks sebelum analisis.                                |
| TF-IDF            | Metode pembobotan kata berdasarkan frekuensi dan tingkat kepentingannya dalam dokumen. |
| Cosine Similarity | Metode untuk menghitung tingkat kemiripan dua vektor dokumen.                          |
| Pair Similarity   | Nilai kemiripan antara dua jawaban mahasiswa.                                          |
| Ranking           | Urutan pasangan jawaban berdasarkan nilai similarity.                                  |
| Analysis ID       | Identitas unik untuk satu proses analisis.                                             |
| Storage           | Direktori lokal untuk menyimpan CSV, PNG, dan metadata hasil analisis.                 |

---

## 11. Penutup

Dokumentasi UML ini menjadi acuan untuk implementasi SimComplexity agar alur sistem, pembagian tanggung jawab komponen, dan hubungan data tetap konsisten.

Diagram dapat diperbarui apabila terdapat perubahan pada kebutuhan sistem, arsitektur backend, struktur database, atau alur interaksi pengguna.

Dokumen ini digunakan bersama:

- `PRD.md`
- `DESIGN.md`
- `DesignSystem.md`
- `Architecture.md`
- `Database.md`
