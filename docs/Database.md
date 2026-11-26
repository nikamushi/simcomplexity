# Database.md

# SimComplexity — Database Design Specification

## 1. Overview

SimComplexity menggunakan SQLite sebagai database lokal untuk menyimpan metadata dataset, informasi mahasiswa, keanggotaan mahasiswa dalam dataset, dan riwayat analisis.

File hasil analisis seperti jawaban asli, pasangan similarity, ranking, CSV, PNG, dan metadata tambahan disimpan pada filesystem.

Database menggunakan:

- **Database:** SQLite
- **ORM:** SQLModel
- **Migration:** Alembic
- **Primary Key:** UUID
- **Date and Time:** ISO 8601
- **Storage:** Local filesystem

### 1.1 Database principles

1. Metadata utama disimpan dalam SQLite.
2. File hasil analisis disimpan terpisah dari database.
3. Setiap dataset dapat memiliki banyak riwayat analisis.
4. Satu mahasiswa dapat muncul dalam beberapa dataset.
5. NIM bukan primary key global.
6. Kombinasi dataset, NIM, dan tipe tugas harus unik.
7. Penghapusan dataset tidak menghapus riwayat analisis.
8. Penghapusan analisis menghapus metadata dan direktori hasil analisis terkait.
9. Riwayat analisis menyimpan snapshot metadata agar tetap dapat dibaca setelah dataset dihapus.

---

## 2. Database Architecture

### 2.1 Main tables

Database memiliki empat tabel utama:

| Table              | Responsibility                                        |
| ------------------ | ----------------------------------------------------- |
| `datasets`         | Menyimpan metadata dataset                            |
| `students`         | Menyimpan identitas mahasiswa                         |
| `dataset_students` | Menghubungkan mahasiswa dengan dataset dan tipe tugas |
| `analyses`         | Menyimpan riwayat dan status analisis                 |

### 2.2 Storage separation

Data dibagi menjadi dua lokasi:

**SQLite**

- Dataset metadata.
- Student identity.
- Dataset membership.
- Analysis history.
- Analysis status.
- Analysis snapshot.
- Relative path hasil analisis.

**Filesystem**

- Jawaban asli.
- Jawaban hasil preprocessing jika diperlukan.
- Pasangan similarity.
- Ranking.
- Statistik hasil analisis.
- Grafik PNG.
- CSV export.
- Metadata JSON.

Pemisahan ini menghindari penyimpanan file besar sebagai BLOB di SQLite.

---

## 3. Entity Relationship Diagram

```mermaid
erDiagram
    DATASETS ||--o{ DATASET_STUDENTS : contains
    STUDENTS ||--o{ DATASET_STUDENTS : participates
    DATASETS o|--o{ ANALYSES : has

    DATASETS {
        string id PK
        string name
        string description
        integer file_count
        integer student_count
        datetime created_at
        datetime updated_at
    }

    STUDENTS {
        string id PK
        string nim
        datetime created_at
        datetime updated_at
    }

    DATASET_STUDENTS {
        string id PK
        string dataset_id FK
        string student_id FK
        string tipe
        boolean q1_available
        boolean q2_available
        boolean q3_available
        string source_filename
        datetime created_at
    }

    ANALYSES {
        string id PK
        string dataset_id FK
        string dataset_name_snapshot
        string status
        integer progress
        string current_stage
        integer file_count_snapshot
        integer student_count_snapshot
        string type_distribution_snapshot
        string tfidf_config_snapshot
        string result_path
        string error_message
        datetime created_at
        datetime started_at
        datetime completed_at
        datetime updated_at
    }
```

### 3.1 Relationship explanation

**Dataset → DatasetStudent**

- Satu dataset memiliki banyak record keanggotaan mahasiswa.
- Penghapusan dataset menghapus record keanggotaannya.

**Student → DatasetStudent**

- Satu mahasiswa dapat memiliki banyak record keanggotaan.
- Penghapusan satu dataset tidak otomatis menghapus data mahasiswa yang masih digunakan dataset lain.

**Dataset → Analysis**

- Satu dataset dapat memiliki banyak riwayat analisis.
- Dataset dapat dihapus tanpa menghapus riwayat analisis.
- Ketika dataset dihapus, `dataset_id` pada analisis menjadi `NULL`.
- Snapshot metadata tetap dipertahankan.

---

## 4. Table Specification

## 4.1 Table: datasets

Menyimpan metadata setiap dataset.

| Column          | Type     | Constraint          | Description              |
| --------------- | -------- | ------------------- | ------------------------ |
| `id`            | TEXT     | PK, NOT NULL        | UUID dataset             |
| `name`          | TEXT     | NOT NULL            | Nama dataset             |
| `description`   | TEXT     | NULL                | Deskripsi dataset        |
| `file_count`    | INTEGER  | NOT NULL, DEFAULT 0 | Jumlah file notebook     |
| `student_count` | INTEGER  | NOT NULL, DEFAULT 0 | Jumlah mahasiswa unik    |
| `created_at`    | DATETIME | NOT NULL            | Waktu dataset dibuat     |
| `updated_at`    | DATETIME | NOT NULL            | Waktu dataset diperbarui |

### Constraints

- `id` menggunakan UUID.
- `name` wajib diisi.
- `file_count` tidak boleh negatif.
- `student_count` tidak boleh negatif.

### Notes

`file_count` dan `student_count` merupakan metadata ringkasan dataset. Nilainya diperbarui melalui service ketika dataset berubah.

---

## 4.2 Table: students

Menyimpan identitas mahasiswa.

| Column       | Type     | Constraint   | Description             |
| ------------ | -------- | ------------ | ----------------------- |
| `id`         | TEXT     | PK, NOT NULL | UUID mahasiswa          |
| `nim`        | TEXT     | NOT NULL     | Nomor induk mahasiswa   |
| `created_at` | DATETIME | NOT NULL     | Waktu record dibuat     |
| `updated_at` | DATETIME | NOT NULL     | Waktu record diperbarui |

### Constraints

- `id` menggunakan UUID.
- `nim` wajib diisi.
- NIM tidak dibuat UNIQUE secara global.

### Reason for non-unique NIM

NIM merupakan identitas mahasiswa yang digunakan dalam satu dataset, tetapi tidak dijadikan primary key global.

Desain ini memungkinkan data mahasiswa di beberapa dataset dikelola secara independen tanpa memaksakan satu identitas global yang dapat menimbulkan konflik pada proses impor.

Ketika mahasiswa yang sama muncul pada dataset berbeda, aplikasi dapat menggunakan record mahasiswa yang sama jika identitasnya dapat dipastikan, atau membuat record terpisah sesuai strategi importer.

---

## 4.3 Table: dataset_students

Tabel penghubung antara dataset dan mahasiswa.

Tabel ini juga menyimpan tipe tugas serta kelengkapan jawaban mahasiswa dalam dataset tertentu.

| Column            | Type     | Constraint              | Description               |
| ----------------- | -------- | ----------------------- | ------------------------- |
| `id`              | TEXT     | PK, NOT NULL            | UUID membership           |
| `dataset_id`      | TEXT     | FK, NOT NULL            | Referensi dataset         |
| `student_id`      | TEXT     | FK, NOT NULL            | Referensi mahasiswa       |
| `tipe`            | TEXT     | NOT NULL                | A1 atau A2                |
| `q1_available`    | BOOLEAN  | NOT NULL, DEFAULT FALSE | Ketersediaan jawaban Q1   |
| `q2_available`    | BOOLEAN  | NOT NULL, DEFAULT FALSE | Ketersediaan jawaban Q2   |
| `q3_available`    | BOOLEAN  | NOT NULL, DEFAULT FALSE | Ketersediaan jawaban Q3   |
| `source_filename` | TEXT     | NULL                    | Nama file notebook sumber |
| `created_at`      | DATETIME | NOT NULL                | Waktu record dibuat       |

### Constraints

- `dataset_id` harus mengarah ke `datasets.id`.
- `student_id` harus mengarah ke `students.id`.
- `tipe` hanya boleh bernilai `A1` atau `A2`.
- Kombinasi dataset, NIM, dan tipe tugas harus unik.
- Kelengkapan jawaban disimpan sebagai boolean.

### Unique constraint

Secara konseptual:

```sql
UNIQUE(dataset_id, student_id, tipe)
```

Namun karena aturan bisnis menggunakan NIM sebagai identitas dalam satu dataset, validasi keunikan juga harus memastikan:

```sql
UNIQUE(dataset_id, nim, tipe)
```

SQLite tidak dapat menerapkan UNIQUE constraint lintas tabel secara langsung. Oleh karena itu, ada dua pilihan implementasi:

1. Menyimpan NIM sebagai kolom tambahan pada `dataset_students` dan menerapkan `UNIQUE(dataset_id, nim, tipe)`.
2. Memastikan keunikan melalui query dan transaksi pada `DatasetService`.

**Rekomendasi:** gunakan pilihan pertama agar aturan keunikan dapat dijamin langsung oleh database.

Dengan demikian, skema final `dataset_students` menambahkan:

| Column | Type | Constraint | Description                         |
| ------ | ---- | ---------- | ----------------------------------- |
| `nim`  | TEXT | NOT NULL   | Snapshot NIM mahasiswa pada dataset |

Unique constraint final:

```sql
UNIQUE(dataset_id, nim, tipe)
```

Kolom `student_id` tetap digunakan untuk relasi ke tabel `students`.

### Duplicate handling

Jika ditemukan NIM dan tipe tugas yang sama pada satu dataset:

- Notebook valid pertama digunakan.
- Notebook berikutnya dicatat sebagai duplikat.
- Data yang sudah diterima tidak ditimpa.

---

## 4.4 Table: analyses

Menyimpan riwayat analisis dan metadata proses.

| Column                       | Type     | Constraint          | Description                          |
| ---------------------------- | -------- | ------------------- | ------------------------------------ |
| `id`                         | TEXT     | PK, NOT NULL        | UUID analisis                        |
| `dataset_id`                 | TEXT     | FK, NULL            | Referensi dataset                    |
| `dataset_name_snapshot`      | TEXT     | NOT NULL            | Nama dataset saat analisis           |
| `status`                     | TEXT     | NOT NULL            | Status analisis                      |
| `progress`                   | INTEGER  | NOT NULL, DEFAULT 0 | Persentase progress                  |
| `current_stage`              | TEXT     | NULL                | Tahapan aktif                        |
| `file_count_snapshot`        | INTEGER  | NOT NULL            | Jumlah file saat analisis            |
| `student_count_snapshot`     | INTEGER  | NOT NULL            | Jumlah mahasiswa saat analisis       |
| `type_distribution_snapshot` | TEXT     | NOT NULL            | Snapshot distribusi A1/A2 dalam JSON |
| `tfidf_config_snapshot`      | TEXT     | NOT NULL            | Konfigurasi TF-IDF dalam JSON        |
| `app_version`                | TEXT     | NULL                | Versi aplikasi                       |
| `result_path`                | TEXT     | NULL                | Path relatif hasil analisis          |
| `error_message`              | TEXT     | NULL                | Pesan kegagalan                      |
| `created_at`                 | DATETIME | NOT NULL            | Waktu analisis dibuat                |
| `started_at`                 | DATETIME | NULL                | Waktu analisis dimulai               |
| `completed_at`               | DATETIME | NULL                | Waktu analisis selesai               |
| `updated_at`                 | DATETIME | NOT NULL            | Waktu record diperbarui              |

### Status values

Status yang diperbolehkan:

| Status       | Description         |
| ------------ | ------------------- |
| `pending`    | Menunggu proses     |
| `processing` | Sedang diproses     |
| `completed`  | Berhasil            |
| `failed`     | Gagal atau terhenti |

### Constraints

- `progress` harus berada pada rentang 0–100.
- `status` hanya boleh menggunakan nilai yang ditentukan.
- `dataset_id` boleh NULL ketika dataset sudah dihapus.
- `dataset_name_snapshot` tetap tersedia.
- `result_path` menggunakan path relatif terhadap storage.
- `error_message` diisi ketika proses gagal.

### Snapshot metadata

Snapshot diperlukan agar riwayat analisis tetap dapat ditampilkan setelah dataset sumber dihapus.

Snapshot minimal berisi:

- Nama dataset.
- Jumlah file.
- Jumlah mahasiswa.
- Distribusi A1/A2.
- Konfigurasi TF-IDF.
- Versi aplikasi.
- Waktu mulai dan selesai.

---

## 5. Foreign Key and Delete Rules

### 5.1 Foreign key definitions

| Child Table        | Foreign Key  | Parent Table  | On Delete |
| ------------------ | ------------ | ------------- | --------- |
| `dataset_students` | `dataset_id` | `datasets.id` | CASCADE   |
| `dataset_students` | `student_id` | `students.id` | RESTRICT  |
| `analyses`         | `dataset_id` | `datasets.id` | SET NULL  |

### 5.2 Dataset deletion

Ketika dataset dihapus:

1. Record pada `datasets` dihapus.
2. Record `dataset_students` terkait ikut dihapus melalui CASCADE.
3. Record mahasiswa pada `students` tidak otomatis dihapus.
4. Riwayat `analyses` tetap tersedia.
5. `analyses.dataset_id` menjadi NULL.
6. Snapshot metadata analisis tetap dipertahankan.
7. File hasil analisis tidak dihapus.

### 5.3 Student deletion

Record mahasiswa tidak boleh dihapus jika masih digunakan oleh `dataset_students`.

Penghapusan mahasiswa harus melalui pemeriksaan relasi terlebih dahulu.

### 5.4 Analysis deletion

Ketika analisis dihapus:

1. Ambil `result_path` dari database.
2. Validasi path terhadap direktori storage.
3. Hapus record analisis.
4. Hapus direktori hasil analisis terkait.
5. Catat kegagalan penghapusan file jika terjadi.

Penghapusan database dan filesystem tidak berada dalam satu transaksi atomik. Karena itu, implementasi harus menangani kemungkinan salah satu operasi berhasil sementara operasi lainnya gagal.

Strategi yang disarankan:

- Validasi path terlebih dahulu.
- Hapus record dan file melalui service yang terkontrol.
- Jika penghapusan file gagal, catat error dan sediakan mekanisme cleanup.
- Jangan pernah menghapus direktori di luar root storage.

---

## 6. Database Indexes

Index digunakan untuk mempercepat query yang sering dilakukan.

| Table              | Index                     | Purpose                              |
| ------------------ | ------------------------- | ------------------------------------ |
| `datasets`         | `idx_datasets_created_at` | Sorting dataset terbaru              |
| `students`         | `idx_students_nim`        | Pencarian berdasarkan NIM            |
| `dataset_students` | `idx_ds_dataset_id`       | Filter berdasarkan dataset           |
| `dataset_students` | `idx_ds_student_id`       | Pencarian membership mahasiswa       |
| `dataset_students` | `idx_ds_nim`              | Pencarian NIM dalam dataset          |
| `dataset_students` | `uq_ds_dataset_nim_tipe`  | Menjamin keunikan dataset, NIM, tipe |
| `analyses`         | `idx_analyses_dataset_id` | Riwayat berdasarkan dataset          |
| `analyses`         | `idx_analyses_status`     | Filter status analisis               |
| `analyses`         | `idx_analyses_created_at` | Sorting riwayat terbaru              |

Index tambahan dapat ditambahkan jika pola query aktual membutuhkannya.

---

## 7. Data Storage Architecture

### 7.1 Directory structure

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
    │       ├── answers/
    │       │   ├── A1_Q1.json
    │       │   ├── A1_Q2.json
    │       │   ├── A1_Q3.json
    │       │   ├── A2_Q1.json
    │       │   ├── A2_Q2.json
    │       │   └── A2_Q3.json
    │       └── charts/
    │           ├── similarity_distribution.png
    │           └── average_similarity.png
    │
    ├── backups/
    └── temp/
```

### 7.2 File responsibilities

**metadata.json**

- Informasi analisis.
- Konfigurasi metode.
- Ringkasan kelompok.

**summary.csv**

- Statistik setiap kelompok.

**pair_results/**

- Seluruh pasangan similarity.
- Ranking.
- NIM mahasiswa.
- Nilai similarity.

**answers/**

- Jawaban asli dan informasi dokumen terkait.

**charts/**

- Visualisasi hasil dalam format PNG.

**backups/**

- Arsip backup database dan hasil analisis.

**temp/**

- File sementara saat upload dan pemrosesan.

### 7.3 Storage path

Database menyimpan path relatif terhadap direktori storage.

Contoh:

```text
analyses/550e8400-e29b-41d4-a716-446655440000/summary.csv
```

Jangan menyimpan absolute path sistem operasi sebagai referensi utama.

### 7.4 Original notebook policy

Notebook asli tidak disimpan permanen oleh aplikasi.

Notebook hanya digunakan selama proses upload, validasi, dan ekstraksi. File sementara dibersihkan setelah proses selesai atau dibatalkan.

---

## 8. Data Format and Serialization

### 8.1 UUID

Semua primary key menggunakan UUID yang disimpan sebagai TEXT pada SQLite.

Contoh:

```text
550e8400-e29b-41d4-a716-446655440000
```

### 8.2 Date and time

Timestamp disimpan dalam format ISO 8601.

Contoh:

```text
2026-11-27T01:08:00+08:00
```

Gunakan timezone yang konsisten pada seluruh aplikasi.

Rekomendasi:

- Simpan waktu secara konsisten dalam UTC.
- Konversi ke timezone lokal hanya ketika ditampilkan di frontend.

### 8.3 Boolean

SQLite tidak memiliki tipe BOOLEAN khusus. Gunakan INTEGER dengan nilai:

- `0` = False.
- `1` = True.

SQLModel dapat memetakan nilai tersebut menjadi boolean.

### 8.4 JSON fields

Kolom berikut menyimpan JSON sebagai TEXT:

- `type_distribution_snapshot`
- `tfidf_config_snapshot`

Contoh distribusi tipe:

```json
{
  "A1": 29,
  "A2": 34
}
```

Contoh konfigurasi:

```json
{
  "ngram_range": [1, 2],
  "use_idf": true,
  "smooth_idf": true,
  "sublinear_tf": false,
  "norm": "l2",
  "min_df": 1
}
```

Validasi struktur JSON dilakukan pada application layer.

---

## 9. SQL Schema Reference

Contoh skema konseptual SQLite:

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE datasets (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    file_count INTEGER NOT NULL DEFAULT 0
        CHECK (file_count >= 0),
    student_count INTEGER NOT NULL DEFAULT 0
        CHECK (student_count >= 0),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE students (
    id TEXT PRIMARY KEY,
    nim TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE dataset_students (
    id TEXT PRIMARY KEY,
    dataset_id TEXT NOT NULL,
    student_id TEXT NOT NULL,
    nim TEXT NOT NULL,
    tipe TEXT NOT NULL
        CHECK (tipe IN ('A1', 'A2')),
    q1_available INTEGER NOT NULL DEFAULT 0
        CHECK (q1_available IN (0, 1)),
    q2_available INTEGER NOT NULL DEFAULT 0
        CHECK (q2_available IN (0, 1)),
    q3_available INTEGER NOT NULL DEFAULT 0
        CHECK (q3_available IN (0, 1)),
    source_filename TEXT,
    created_at TEXT NOT NULL,

    CONSTRAINT uq_dataset_nim_tipe
        UNIQUE (dataset_id, nim, tipe),

    FOREIGN KEY (dataset_id)
        REFERENCES datasets(id)
        ON DELETE CASCADE,

    FOREIGN KEY (student_id)
        REFERENCES students(id)
        ON DELETE RESTRICT
);

CREATE TABLE analyses (
    id TEXT PRIMARY KEY,
    dataset_id TEXT,
    dataset_name_snapshot TEXT NOT NULL,
    status TEXT NOT NULL
        CHECK (
            status IN (
                'pending',
                'processing',
                'completed',
                'failed'
            )
        ),
    progress INTEGER NOT NULL DEFAULT 0
        CHECK (progress BETWEEN 0 AND 100),
    current_stage TEXT,
    file_count_snapshot INTEGER NOT NULL DEFAULT 0,
    student_count_snapshot INTEGER NOT NULL DEFAULT 0,
    type_distribution_snapshot TEXT NOT NULL,
    tfidf_config_snapshot TEXT NOT NULL,
    app_version TEXT,
    result_path TEXT,
    error_message TEXT,
    created_at TEXT NOT NULL,
    started_at TEXT,
    completed_at TEXT,
    updated_at TEXT NOT NULL,

    FOREIGN KEY (dataset_id)
        REFERENCES datasets(id)
        ON DELETE SET NULL
);

CREATE INDEX idx_datasets_created_at
    ON datasets(created_at);

CREATE INDEX idx_students_nim
    ON students(nim);

CREATE INDEX idx_ds_dataset_id
    ON dataset_students(dataset_id);

CREATE INDEX idx_ds_student_id
    ON dataset_students(student_id);

CREATE INDEX idx_ds_nim
    ON dataset_students(nim);

CREATE INDEX idx_analyses_dataset_id
    ON analyses(dataset_id);

CREATE INDEX idx_analyses_status
    ON analyses(status);

CREATE INDEX idx_analyses_created_at
    ON analyses(created_at);
```

Catatan:

- Skema ini merupakan referensi implementasi.
- Pembuatan tabel sebenarnya dilakukan melalui SQLModel dan Alembic.
- `PRAGMA foreign_keys = ON` harus diaktifkan pada setiap koneksi SQLite.
- Penambahan atau perubahan kolom dilakukan melalui migration, bukan modifikasi database manual.

---

## 10. SQLModel Implementation Reference

Contoh representasi model inti menggunakan SQLModel:

```python
from datetime import datetime, timezone
from uuid import uuid4

from sqlmodel import SQLModel, Field, Relationship


def utc_now():
    return datetime.now(timezone.utc)


class Dataset(SQLModel, table=True):
    __tablename__ = "datasets"

    id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )
    name: str
    description: str | None = None
    file_count: int = 0
    student_count: int = 0
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    members: list["DatasetStudent"] = Relationship(
        back_populates="dataset"
    )
    analyses: list["Analysis"] = Relationship(
        back_populates="dataset"
    )


class Student(SQLModel, table=True):
    __tablename__ = "students"

    id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )
    nim: str
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    memberships: list["DatasetStudent"] = Relationship(
        back_populates="student"
    )


class DatasetStudent(SQLModel, table=True):
    __tablename__ = "dataset_students"

    id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )
    dataset_id: str = Field(foreign_key="datasets.id")
    student_id: str = Field(foreign_key="students.id")
    nim: str
    tipe: str

    q1_available: bool = False
    q2_available: bool = False
    q3_available: bool = False

    source_filename: str | None = None
    created_at: datetime = Field(default_factory=utc_now)

    dataset: Dataset = Relationship(back_populates="members")
    student: Student = Relationship(back_populates="memberships")


class Analysis(SQLModel, table=True):
    __tablename__ = "analyses"

    id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )
    dataset_id: str | None = Field(
        default=None,
        foreign_key="datasets.id"
    )

    dataset_name_snapshot: str
    status: str = "pending"
    progress: int = 0
    current_stage: str | None = None

    file_count_snapshot: int = 0
    student_count_snapshot: int = 0

    type_distribution_snapshot: str
    tfidf_config_snapshot: str

    app_version: str | None = None
    result_path: str | None = None
    error_message: str | None = None

    created_at: datetime = Field(default_factory=utc_now)
    started_at: datetime | None = None
    completed_at: datetime | None = None
    updated_at: datetime = Field(default_factory=utc_now)

    dataset: Dataset | None = Relationship(
        back_populates="analyses"
    )
```

Implementasi final harus menambahkan:

- Unique constraint pada `dataset_id`, `nim`, dan `tipe`.
- Check constraint untuk tipe dan status.
- Index.
- Foreign key delete behavior.
- Konfigurasi SQLite.
- Validasi Pydantic/SQLModel.
- Alembic migration.

Contoh model di atas merupakan referensi struktur, bukan pengganti migration dan constraint database.

---

## 11. Data Integrity Rules

### 11.1 Dataset integrity

- Dataset harus memiliki nama.
- Jumlah file tidak boleh negatif.
- Jumlah mahasiswa tidak boleh negatif.
- Dataset ID harus unik.

### 11.2 Student integrity

- NIM tidak boleh kosong.
- NIM disimpan sebagai TEXT agar format identitas tetap terjaga.
- NIM tidak dijadikan primary key global.

### 11.3 Dataset membership integrity

- Mahasiswa hanya dapat memiliki satu membership untuk kombinasi dataset, NIM, dan tipe yang sama.
- Tipe hanya A1 atau A2.
- Status kelengkapan Q1/Q2/Q3 harus berupa boolean.
- Membership harus merujuk pada dataset dan mahasiswa yang tersedia.

### 11.4 Analysis integrity

- Setiap analisis memiliki UUID unik.
- Status hanya menggunakan nilai yang diperbolehkan.
- Progress berada pada rentang 0–100.
- Analisis completed harus memiliki hasil yang dapat diakses.
- Analisis failed harus menyimpan informasi kegagalan jika tersedia.
- Snapshot dataset tidak boleh hilang ketika dataset dihapus.

### 11.5 Filesystem integrity

- `result_path` harus berada di bawah root storage.
- File hasil harus dimiliki oleh satu `analysis_id`.
- File hasil tidak boleh ditimpa oleh analisis lain.
- Folder analisis yang tidak lagi memiliki record database harus dapat diidentifikasi untuk cleanup.

---

## 12. Analysis Result Data Structure

Hasil analisis tidak disimpan sebagai tabel utama SQLite.

Hasil disimpan pada direktori berdasarkan `analysis_id`.

### 12.1 Pair result CSV

Setiap kelompok memiliki file CSV sendiri.

Contoh kolom:

| Column       | Description             |
| ------------ | ----------------------- |
| `rank`       | Ranking pasangan        |
| `nim_1`      | NIM mahasiswa pertama   |
| `nim_2`      | NIM mahasiswa kedua     |
| `tipe`       | A1 atau A2              |
| `question`   | Q1, Q2, atau Q3         |
| `similarity` | Nilai Cosine Similarity |

### 12.2 Answer JSON

File jawaban menyimpan dokumen asli yang diperlukan untuk menampilkan detail perbandingan.

Contoh:

```json
{
  "group": "A1_Q1",
  "documents": [
    {
      "document_id": "doc-001",
      "nim": "2511102441058",
      "original_answer": "Contoh jawaban mahasiswa..."
    },
    {
      "document_id": "doc-002",
      "nim": "2511102441277",
      "original_answer": "Contoh jawaban mahasiswa..."
    }
  ]
}
```

### 12.3 Summary CSV

Kolom ringkasan:

- `group`
- `jumlah_pasangan`
- `minimum`
- `maksimum`
- `rata_rata`
- `median`
- `std`

### 12.4 Data consistency

CSV dan JSON harus menggunakan identitas dokumen yang konsisten agar pasangan similarity dapat dihubungkan dengan jawaban asli yang benar.

---

## 13. Database Lifecycle

### 13.1 Create dataset

1. Pengguna mengunggah notebook.
2. Backend memvalidasi file.
3. Backend mengekstraksi identitas mahasiswa dan jawaban.
4. Dataset dibuat.
5. Data mahasiswa dibuat atau digunakan kembali sesuai strategi identitas.
6. Membership disimpan.
7. Metadata jumlah file dan mahasiswa diperbarui.

### 13.2 Create analysis

1. Pengguna memilih dataset.
2. Backend membuat record analisis.
3. Status awal adalah `pending`.
4. Proses analisis dijalankan.
5. Status dan progress diperbarui.
6. File hasil disimpan.
7. Status menjadi `completed` atau `failed`.

### 13.3 Read analysis history

1. Frontend meminta daftar analisis.
2. Backend mengambil metadata dari SQLite.
3. Backend mengembalikan snapshot dan status.
4. Frontend menampilkan riwayat.
5. Ketika hasil dipilih, frontend mengambil data hasil dari storage melalui API.

### 13.4 Delete dataset

1. Pengguna mengonfirmasi penghapusan.
2. Backend menghapus dataset.
3. Membership ikut terhapus.
4. Data mahasiswa yang masih direferensikan dipertahankan.
5. `dataset_id` pada analisis menjadi NULL.
6. Riwayat dan file hasil analisis tetap ada.

### 13.5 Delete analysis

1. Pengguna mengonfirmasi penghapusan.
2. Backend memeriksa record analisis.
3. Backend memvalidasi path hasil.
4. Metadata analisis dan folder hasil dihapus melalui proses terkontrol.
5. Backend mengembalikan status penghapusan.

---

## 14. Backup and Restore

### 14.1 Backup content

Backup mencakup:

- Database SQLite.
- Seluruh direktori hasil analisis.
- Metadata JSON dan file pendukung.

Notebook asli tidak termasuk karena aplikasi tidak menyimpannya secara permanen.

### 14.2 Backup format

Gunakan ZIP.

Contoh struktur:

```text
simcomplexity-backup-{timestamp}.zip
│
├── database/
│   └── simcomplexity.db
│
└── storage/
    └── analyses/
        └── ...
```

### 14.3 Backup consistency

Untuk menjaga konsistensi:

- Gunakan mekanisme backup SQLite yang aman, misalnya SQLite Online Backup API.
- Pastikan tidak ada proses restore bersamaan.
- Pastikan file hasil analisis yang direferensikan database ikut disertakan.
- Simpan manifest backup untuk mencatat versi format backup dan waktu pembuatan.

### 14.4 Restore rules

- Validasi arsip ZIP sebelum ekstraksi.
- Tolak path traversal dan file di luar struktur backup yang diperbolehkan.
- Validasi database dan manifest.
- Buat backup kondisi saat ini sebelum restore.
- Pulihkan database dan storage sebagai satu operasi terkoordinasi.
- Jangan menjalankan restore ketika analisis sedang berjalan.

---

## 15. SQLite Configuration

Konfigurasi yang disarankan:

```python
from sqlalchemy import event
from sqlmodel import create_engine

DATABASE_URL = "sqlite:///./simcomplexity.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False,
        "timeout": 30
    }
)


@event.listens_for(engine, "connect")
def configure_sqlite(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.execute("PRAGMA busy_timeout = 30000")

    cursor.close()
```

WAL mode dapat diaktifkan pada inisialisasi database:

```sql
PRAGMA journal_mode = WAL;
```

Catatan:

- Foreign key enforcement harus aktif pada setiap koneksi.
- WAL membantu meningkatkan perilaku baca/tulis untuk penggunaan lokal.
- WAL tidak menghilangkan seluruh kemungkinan database locked.
- Gunakan transaksi untuk operasi yang berkaitan.
- Jangan menghapus file database ketika aplikasi sedang berjalan.

---

## 16. Migration Strategy

Alembic digunakan untuk mengelola perubahan schema.

Ketentuan:

- Setiap perubahan schema dibuat sebagai migration.
- Jangan mengubah tabel secara manual pada database yang sudah digunakan.
- Migration harus dapat diuji.
- Backup database sebelum perubahan besar.
- Gunakan migration revision yang berurutan.
- Uji upgrade dan downgrade jika downgrade didukung.

Contoh perintah:

```bash
alembic revision --autogenerate -m "create initial schema"
alembic upgrade head
```

Migration awal mencakup:

- `datasets`
- `students`
- `dataset_students`
- `analyses`
- Foreign key.
- Unique constraint.
- Check constraint.
- Index.

---

## 17. Data Retention Policy

### 17.1 Dataset

Dataset disimpan sampai dosen menghapusnya secara manual.

### 17.2 Student records

Data mahasiswa dipertahankan selama masih digunakan oleh dataset.

Record mahasiswa yang tidak lagi direferensikan dapat dibersihkan melalui proses maintenance yang aman.

### 17.3 Analysis history

Riwayat analisis disimpan sampai dosen menghapusnya secara manual.

### 17.4 Analysis files

File hasil analisis dipertahankan selama riwayat analisis masih tersedia.

### 17.5 Temporary files

File upload sementara dibersihkan setelah proses selesai, gagal, atau dibatalkan.

---

## 18. Database Maintenance

Operasi maintenance yang disarankan:

- Memeriksa integritas database.
- Memeriksa foreign key.
- Memeriksa folder hasil tanpa record analisis.
- Memeriksa record analisis dengan file hasil yang hilang.
- Membersihkan file sementara yang tertinggal.
- Membuat backup berkala secara manual.
- Memastikan kapasitas storage mencukupi.

Perintah pemeriksaan SQLite:

```sql
PRAGMA integrity_check;
PRAGMA foreign_key_check;
```

Cleanup harus dilakukan dengan hati-hati dan tidak boleh menghapus hasil analisis yang masih valid.

---

## 19. Database Acceptance Criteria

Database dianggap memenuhi kebutuhan apabila:

1. SQLite digunakan sebagai database utama.
2. SQLModel digunakan untuk ORM.
3. Alembic digunakan untuk migration.
4. Terdapat empat tabel utama: `datasets`, `students`, `dataset_students`, dan `analyses`.
5. Semua primary key menggunakan UUID.
6. NIM tidak dijadikan primary key global.
7. Kombinasi dataset, NIM, dan tipe tugas bersifat unik.
8. Tipe tugas hanya A1 atau A2.
9. Kelengkapan jawaban Q1/Q2/Q3 disimpan secara terstruktur.
10. Dataset dapat memiliki banyak riwayat analisis.
11. Snapshot metadata analisis tetap tersedia setelah dataset dihapus.
12. Penghapusan dataset tidak menghapus file hasil analisis.
13. Penghapusan analisis menghapus metadata dan direktori hasilnya.
14. Path file disimpan secara relatif terhadap storage.
15. Foreign key enforcement aktif.
16. Index dibuat untuk query utama.
17. Backup mencakup database dan storage.
18. Restore melakukan validasi sebelum mengganti data.
19. Jawaban asli dan hasil similarity disimpan di filesystem.
20. File notebook asli tidak disimpan permanen.

---

## 20. Related Documents

- `PRD.md` — Kebutuhan produk dan aturan bisnis.
- `DESIGN.md` — Struktur halaman dan interaksi UI/UX.
- `DesignSystem.md` — Standar visual dan komponen.
- `Architecture.md` — Arsitektur teknis aplikasi.
- `UML.md` — Diagram sistem, alur proses, dan relasi komponen.

Dokumen ini menjadi acuan implementasi database SimComplexity dan harus konsisten dengan aturan bisnis pada PRD serta arsitektur pada Architecture.md.
