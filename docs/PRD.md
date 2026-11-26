# Product Requirements Document (PRD) — SimComplexity

**Nama Produk:** SimComplexity  
**Jenis Aplikasi:** Local Web Application  
**Versi Dokumen:** 1.0  
**Status:** Baseline Kebutuhan Produk  
**Target Pengguna:** Dosen  
**Bahasa Antarmuka:** Bahasa Indonesia

---

## 1. Ringkasan Produk

SimComplexity adalah aplikasi web lokal yang dikembangkan untuk membantu dosen mengeksplorasi dan menganalisis kemiripan tekstual jawaban mahasiswa menggunakan metode **Term Frequency–Inverse Document Frequency (TF-IDF)** dan **Cosine Similarity**.

Aplikasi ini dikembangkan berdasarkan penelitian yang menganalisis kemiripan jawaban mahasiswa pada penyelesaian permasalahan algoritma menggunakan pendekatan Brute Force (A1) dan Greedy (A2).

SimComplexity menyediakan dua fungsi utama:

1. **Eksplorasi hasil penelitian:** menampilkan dan menelusuri hasil analisis yang telah tersedia dalam direktori proyek penelitian.
2. **Analisis dataset baru:** menerima beberapa file Jupyter Notebook (`.ipynb`), mengekstrak jawaban mahasiswa, menjalankan pipeline preprocessing dan analisis similarity, serta menyimpan hasilnya sebagai riwayat analisis.

Hasil analisis disajikan dalam bentuk dashboard, statistik deskriptif, ranking pasangan jawaban, perbandingan teks jawaban, grafik, dan file CSV yang dapat diunduh.

SimComplexity merupakan alat bantu analisis kemiripan tekstual. Nilai similarity tidak dimaksudkan sebagai penilaian kebenaran jawaban maupun bukti langsung terjadinya plagiarisme.

## 2. Latar Belakang

Penelitian yang menjadi dasar pengembangan SimComplexity menghasilkan berbagai artefak, seperti:

- Dataset notebook mahasiswa.
- Hasil ekstraksi jawaban.
- Hasil preprocessing.
- Representasi TF-IDF.
- Matriks Cosine Similarity.
- Data pasangan jawaban.
- Statistik deskriptif.
- Grafik visualisasi.
- Ringkasan dan kesimpulan penelitian.

Artefak tersebut tersimpan dalam beberapa direktori dan notebook yang berbeda. Kondisi ini membuat proses eksplorasi dan penelusuran hasil membutuhkan akses langsung terhadap file penelitian.

Selain itu, ketika dosen ingin melakukan analisis terhadap kumpulan notebook baru, diperlukan proses ekstraksi, preprocessing, perhitungan similarity, dan pembuatan visualisasi secara berulang.

SimComplexity dikembangkan untuk mengintegrasikan proses tersebut ke dalam satu aplikasi dengan antarmuka yang lebih mudah digunakan.

Aplikasi akan ditambahkan ke dalam direktori proyek penelitian `UAS/` tanpa mengubah atau merusak notebook dan direktori hasil penelitian yang telah tersedia.

## 3. Permasalahan yang Ingin Diselesaikan

Permasalahan utama yang menjadi dasar pengembangan aplikasi adalah:

1. Hasil penelitian tersebar dalam berbagai direktori dan format file.
2. Eksplorasi pasangan jawaban dengan similarity tertentu membutuhkan pembacaan file secara manual.
3. Perbandingan dua jawaban mahasiswa belum tersedia dalam antarmuka terpadu.
4. Analisis dataset baru membutuhkan proses yang berulang.
5. Diperlukan mekanisme penyimpanan riwayat analisis agar hasil sebelumnya dapat dibuka kembali.
6. Diperlukan fitur ekspor agar hasil analisis dapat digunakan untuk dokumentasi dan pelaporan penelitian.

## 4. Tujuan Produk

Tujuan pengembangan SimComplexity adalah:

1. Menyediakan aplikasi lokal untuk mengeksplorasi hasil penelitian yang sudah tersedia.
2. Memfasilitasi upload dan pemrosesan beberapa notebook mahasiswa sekaligus.
3. Mengimplementasikan preprocessing sesuai pipeline penelitian.
4. Menghitung similarity menggunakan TF-IDF dan Cosine Similarity.
5. Menyajikan hasil analisis berdasarkan kelompok tipe algoritma dan nomor soal.
6. Memudahkan dosen menemukan pasangan jawaban dengan similarity tertinggi.
7. Menyediakan fitur perbandingan jawaban asli secara berdampingan.
8. Menyimpan riwayat analisis secara persisten menggunakan SQLite.
9. Menyediakan fitur ekspor CSV, grafik PNG, backup, dan restore.

## 5. Pengguna dan Hak Akses

### 5.1 Pengguna Utama

Pengguna utama aplikasi adalah **dosen** yang bertanggung jawab melakukan eksplorasi dan analisis kemiripan jawaban mahasiswa.

### 5.2 Hak Akses

MVP hanya menyediakan satu jenis pengguna, yaitu dosen.

Dosen dapat:

- Melihat dataset.
- Mengunggah notebook.
- Memvalidasi data.
- Menjalankan analisis.
- Melihat dashboard.
- Mengeksplorasi pasangan jawaban.
- Membandingkan jawaban mahasiswa.
- Mengunduh hasil analisis.
- Melihat riwayat analisis.
- Menghapus dataset dan riwayat analisis.
- Membuat backup dan melakukan restore data.

### 5.3 Autentikasi

MVP tidak menggunakan sistem login atau autentikasi pengguna.

Aplikasi ditujukan untuk penggunaan lokal pada komputer dosen. Backend secara default hanya boleh diakses melalui localhost.

## 6. Ruang Lingkup Produk

### 6.1 Fitur yang Termasuk dalam MVP

| No. | Fitur                | Deskripsi                                                                                  |
| --- | -------------------- | ------------------------------------------------------------------------------------------ |
| 1   | Dashboard            | Menampilkan ringkasan dataset, statistik similarity, grafik, dan pasangan tertinggi.       |
| 2   | Manajemen Dataset    | Menampilkan, memilih, dan menghapus dataset.                                               |
| 3   | Upload Notebook      | Mengunggah beberapa file `.ipynb` sekaligus.                                               |
| 4   | Validasi Notebook    | Memeriksa struktur notebook, identitas mahasiswa, tipe algoritma, dan kelengkapan jawaban. |
| 5   | Ekstraksi Jawaban    | Mengambil jawaban dari cell Markdown berdasarkan marker penelitian.                        |
| 6   | Data Mahasiswa       | Menampilkan NIM, tipe algoritma, dan kelengkapan jawaban.                                  |
| 7   | Preprocessing        | Memproses teks sesuai pipeline penelitian.                                                 |
| 8   | TF-IDF               | Mengubah dokumen jawaban menjadi representasi numerik TF-IDF.                              |
| 9   | Cosine Similarity    | Menghitung kemiripan seluruh pasangan dokumen dalam kelompok yang sama.                    |
| 10  | Statistik            | Menghasilkan minimum, maksimum, rata-rata, median, dan standar deviasi.                    |
| 11  | Ranking Pasangan     | Menampilkan pasangan jawaban berdasarkan similarity tertinggi.                             |
| 12  | Perbandingan Jawaban | Menampilkan dua jawaban asli secara berdampingan.                                          |
| 13  | Visualisasi          | Menampilkan grafik hasil analisis dalam format PNG.                                        |
| 14  | Ekspor               | Mengunduh tabel hasil dalam CSV dan grafik dalam PNG.                                      |
| 15  | Riwayat Analisis     | Menyimpan dan membuka kembali hasil analisis sebelumnya.                                   |
| 16  | Penghapusan Data     | Menghapus dataset atau riwayat analisis sesuai aturan penyimpanan.                         |
| 17  | Backup dan Restore   | Membuat backup database dan storage dalam ZIP serta memulihkannya.                         |
| 18  | Progress Analisis    | Menampilkan tahapan dan persentase proses analisis.                                        |

### 6.2 Fitur di Luar Ruang Lingkup MVP

Fitur berikut tidak termasuk dalam pengembangan awal:

- Login dan autentikasi pengguna.
- Manajemen role dan hak akses multi-user.
- Kolaborasi antar-dosen.
- Deployment cloud.
- Database eksternal.
- Penilaian otomatis benar atau salah.
- Deteksi plagiarisme secara definitif.
- Klasifikasi similarity menjadi kategori rendah, sedang, atau tinggi menggunakan threshold.
- Penyimpanan permanen file notebook sumber.
- Analisis pemahaman semantik penuh terhadap isi jawaban.

## 7. Konteks dan Struktur Dataset Penelitian

### 7.1 Tipe Algoritma

Penelitian menggunakan dua tipe pendekatan algoritma:

| Kode | Pendekatan  |
| ---- | ----------- |
| A1   | Brute Force |
| A2   | Greedy      |

### 7.2 Struktur Soal

Setiap tipe algoritma memiliki tiga jenis soal:

| Kode | Jenis Jawaban                                   |
| ---- | ----------------------------------------------- |
| Q1   | Jawaban teori                                   |
| Q2   | Solusi algoritma atau penyelesaian permasalahan |
| Q3   | Analisis kompleksitas best-case dan worst-case  |

### 7.3 Kelompok Analisis

Sistem harus memisahkan dokumen ke dalam enam kelompok:

1. `A1_Q1`
2. `A1_Q2`
3. `A1_Q3`
4. `A2_Q1`
5. `A2_Q2`
6. `A2_Q3`

Perbandingan hanya boleh dilakukan terhadap dokumen yang memiliki tipe algoritma dan nomor soal yang sama.

Contoh:

- A1_Q1 hanya dibandingkan dengan A1_Q1.
- A1_Q2 hanya dibandingkan dengan A1_Q2.
- A2_Q3 hanya dibandingkan dengan A2_Q3.

Sistem tidak boleh membandingkan A1 dengan A2 atau Q1 dengan Q2/Q3.

### 7.4 Format Notebook

Input utama aplikasi adalah file Jupyter Notebook dengan ekstensi `.ipynb`.

Jawaban mahasiswa diidentifikasi melalui marker pada cell Markdown:

- `(1A) Jawaban`
- `(2A) Jawaban`
- `(3A) Jawaban`

Cell kode yang digunakan untuk visualisasi graf tidak termasuk dalam proses ekstraksi jawaban.

## 8. Aturan Pengolahan dan Validasi Data

### 8.1 Identifikasi NIM

Sistem mengambil NIM dari konten notebook.

Jika NIM tidak ditemukan, sistem menggunakan nama file sebagai fallback.

Jika NIM tetap tidak dapat diidentifikasi, notebook dicatat sebagai masalah dan tidak diproses.

### 8.2 Identifikasi Tipe Algoritma

Sistem mengidentifikasi tipe A1 atau A2 berdasarkan informasi notebook dan struktur folder/nama file.

Satu notebook diproses sesuai tipe yang berhasil diidentifikasi.

### 8.3 Penanganan Duplikasi

Jika ditemukan notebook dengan kombinasi NIM dan tipe yang sama dalam satu dataset:

- Notebook valid pertama dipertahankan.
- Notebook duplikat berikutnya tidak menggantikan data pertama.
- Duplikasi dicatat sebagai masalah validasi.

### 8.4 Jawaban Kosong

Jika salah satu jawaban kosong:

- Hanya soal tersebut yang dilewati.
- Jawaban lain dalam notebook tetap dapat diproses.
- Status kelengkapan jawaban diperbarui.

### 8.5 Notebook Rusak atau Tidak Lengkap

Notebook yang rusak, tidak dapat dibaca, atau tidak memenuhi kebutuhan identifikasi akan dilewati.

Sistem tetap memproses notebook valid lainnya dan menampilkan daftar masalah.

### 8.6 Ringkasan Sebelum Analisis

Sebelum analisis dijalankan, sistem menampilkan:

- Jumlah file notebook.
- Jumlah mahasiswa teridentifikasi.
- Distribusi mahasiswa A1 dan A2.
- Kelengkapan jawaban Q1, Q2, dan Q3.
- Jumlah file duplikat.
- Jumlah file bermasalah.
- Daftar masalah validasi.

## 9. Metode Analisis

### 9.1 Preprocessing

Preprocessing harus mengikuti pipeline penelitian yang menjadi dasar aplikasi.

Implementasi tidak boleh mengganti konfigurasi preprocessing secara sepihak karena perubahan dapat menyebabkan hasil berbeda dari penelitian.

### 9.2 Custom Tokenizer

Tokenizer yang digunakan dalam penelitian:

```python
def custom_tokenizer(text):
    text = str(text).lower()
    pattern = r"o\s*\([^)]*\)|[a-z]+\d*|\d+"
    return re.findall(pattern, text)
```

Tokenizer tersebut mempertahankan pola notasi kompleksitas seperti `O(n)`, token alfabet yang dapat diikuti angka, dan token numerik.

### 9.3 Konfigurasi TF-IDF

Konfigurasi baseline `TfidfVectorizer`:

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

Konfigurasi tersebut harus digunakan secara konsisten pada analisis baru.

### 9.4 Cosine Similarity

Cosine Similarity digunakan untuk menghitung kemiripan antarrepresentasi TF-IDF.

Sistem menghitung seluruh pasangan unik dalam setiap kelompok dan tidak menghitung perbandingan dokumen dengan dirinya sendiri.

Untuk kelompok dengan jumlah dokumen sebanyak `n`, jumlah pasangan unik adalah:

\[
\frac{n(n-1)}{2}
\]

### 9.5 Pengurutan Hasil

Hasil pasangan diurutkan berdasarkan skor Cosine Similarity dari nilai tertinggi ke terendah.

Sistem menampilkan skor numerik dan ranking tanpa mengelompokkan skor ke kategori threshold.

### 9.6 Statistik Deskriptif

Setiap kelompok menghasilkan:

- Jumlah pasangan.
- Nilai minimum.
- Nilai maksimum.
- Rata-rata.
- Median.
- Standar deviasi.

### 9.7 Batasan Interpretasi

TF-IDF merupakan pendekatan berbasis frekuensi kata dan n-gram. Metode ini tidak sepenuhnya memahami makna semantik, kebenaran algoritma, konteks, atau urutan rute.

Oleh karena itu:

- Skor tinggi tidak otomatis membuktikan plagiarisme.
- Skor rendah tidak menjamin jawaban berbeda secara konseptual.
- Perbandingan rata-rata A1 dan A2 hanya bersifat deskriptif.
- Hasil analisis harus dibaca bersama teks jawaban asli.

MVP tidak menjadikan validasi manual sebagai prasyarat analisis karena ruang lingkup penelitian yang menjadi dasar aplikasi berfokus pada Cosine Similarity. Keterbatasan metode tetap harus dijelaskan kepada pengguna.

## 10. Gambaran Dataset Penelitian Awal

Dataset penelitian awal memiliki karakteristik berikut:

| Keterangan                    |   Jumlah |
| ----------------------------- | -------: |
| Data awal                     | 86 baris |
| Data A1 awal                  |       43 |
| Data A2 awal                  |       43 |
| Mahasiswa setelah pembersihan |       63 |
| Mahasiswa A1                  |       29 |
| Mahasiswa A2                  |       34 |
| Total dokumen jawaban         |      189 |
| Total kelompok analisis       |        6 |
| Total pasangan unik           |    2.901 |

Jumlah pasangan dihitung berdasarkan:

\[
3 \times \binom{29}{2} + 3 \times \binom{34}{2}
= 2.901
\]

Angka tersebut merupakan karakteristik dataset penelitian awal, bukan batasan jumlah mahasiswa yang dapat diproses aplikasi.

## 11. Alur Utama Penggunaan Aplikasi

### 11.1 Eksplorasi Hasil Penelitian

1. Dosen membuka aplikasi.
2. Dosen memilih dataset atau hasil penelitian yang tersedia.
3. Sistem memvalidasi ketersediaan file hasil.
4. Sistem menampilkan ringkasan dataset.
5. Dosen memilih kelompok A1/A2.
6. Dosen memilih soal Q1/Q2/Q3.
7. Sistem menampilkan statistik dan ranking pasangan.
8. Dosen memilih pasangan untuk melihat perbandingan jawaban.
9. Dosen dapat mengunduh CSV atau grafik PNG.

### 11.2 Analisis Notebook Baru

1. Dosen membuka halaman Analisis Similarity.
2. Dosen mengunggah beberapa notebook `.ipynb`.
3. Sistem memvalidasi file.
4. Sistem mengekstrak NIM, tipe algoritma, dan jawaban.
5. Sistem menampilkan ringkasan validasi.
6. Dosen mengonfirmasi proses analisis.
7. Sistem menjalankan pipeline di background.
8. Frontend menampilkan progress melalui polling status.
9. Sistem menyimpan hasil analisis.
10. Dosen membuka dashboard dan mengeksplorasi hasil.

### 11.3 Pengelolaan Riwayat

1. Dosen membuka daftar riwayat analisis.
2. Dosen memilih salah satu analisis.
3. Sistem memuat snapshot dan artefak hasil.
4. Dosen dapat mengeksplorasi hasil atau mengunduh file.
5. Dosen dapat menghapus riwayat jika sudah tidak diperlukan.

## 12. Kebutuhan Fungsional

| ID    | Kebutuhan Fungsional                                                      |
| ----- | ------------------------------------------------------------------------- |
| FR-01 | Sistem menampilkan dashboard dengan ringkasan dataset dan hasil analisis. |
| FR-02 | Sistem menampilkan daftar dataset yang tersedia.                          |
| FR-03 | Sistem memungkinkan dosen memilih dataset untuk dieksplorasi.             |
| FR-04 | Sistem menerima upload beberapa file `.ipynb` sekaligus.                  |
| FR-05 | Sistem memvalidasi struktur dan isi notebook.                             |
| FR-06 | Sistem mengidentifikasi NIM dengan fallback nama file.                    |
| FR-07 | Sistem mengidentifikasi tipe A1 atau A2.                                  |
| FR-08 | Sistem mengekstrak jawaban berdasarkan marker penelitian.                 |
| FR-09 | Sistem mengabaikan cell kode visualisasi graf.                            |
| FR-10 | Sistem mencatat file rusak, duplikat, dan jawaban kosong.                 |
| FR-11 | Sistem menampilkan ringkasan dataset sebelum analisis.                    |
| FR-12 | Sistem menjalankan preprocessing sesuai penelitian.                       |
| FR-13 | Sistem menjalankan TF-IDF menggunakan konfigurasi penelitian.             |
| FR-14 | Sistem menghitung Cosine Similarity untuk seluruh pasangan unik.          |
| FR-15 | Sistem memisahkan hasil ke enam kelompok analisis.                        |
| FR-16 | Sistem menghasilkan statistik deskriptif.                                 |
| FR-17 | Sistem mengurutkan pasangan berdasarkan similarity tertinggi.             |
| FR-18 | Sistem menampilkan perbandingan dua jawaban asli.                         |
| FR-19 | Sistem menyediakan filter dan pencarian pasangan.                         |
| FR-20 | Sistem menampilkan progress tahapan analisis.                             |
| FR-21 | Sistem menyediakan ekspor CSV dan PNG.                                    |
| FR-22 | Sistem menyimpan riwayat analisis secara persisten.                       |
| FR-23 | Sistem dapat membuka kembali riwayat analisis.                            |
| FR-24 | Sistem dapat menghapus dataset tanpa menghapus riwayat analisis terkait.  |
| FR-25 | Sistem dapat menghapus riwayat analisis beserta folder hasilnya.          |
| FR-26 | Sistem menyediakan backup database dan storage dalam ZIP.                 |
| FR-27 | Sistem menyediakan restore dari file backup.                              |
| FR-28 | Sistem menampilkan masalah validasi dan error dengan jelas.               |

## 13. Kebutuhan Nonfungsional

### 13.1 Usability

Antarmuka harus mudah dipahami oleh dosen dan menggunakan Bahasa Indonesia.

### 13.2 Performance

Proses analisis dijalankan di background agar antarmuka tetap responsif.

### 13.3 Reliability

Kegagalan satu notebook tidak boleh menghentikan pemrosesan notebook valid lainnya.

### 13.4 Data Persistence

Metadata dataset, mahasiswa, dan riwayat analisis disimpan dalam SQLite. Artefak hasil disimpan pada filesystem lokal.

### 13.5 Maintainability

Struktur kode harus modular dan memisahkan frontend, API, service, analysis engine, database, serta storage.

### 13.6 Reproducibility

Setiap analisis menyimpan konfigurasi TF-IDF, versi aplikasi, timestamp, dan snapshot metadata dataset.

### 13.7 Security

- Aplikasi berjalan secara lokal.
- Backend secara default hanya bind ke `127.0.0.1`.
- File upload divalidasi.
- Kode dalam notebook tidak boleh dieksekusi.
- Proses restore harus memvalidasi struktur arsip.
- Path file harus dilindungi dari path traversal.

### 13.8 Responsive Design

Antarmuka mendukung desktop, tablet, dan mobile.

## 14. Struktur Halaman Aplikasi

### 14.1 Dashboard

Menampilkan:

- Ringkasan dataset.
- Jumlah mahasiswa.
- Distribusi A1 dan A2.
- Statistik similarity.
- Grafik hasil analisis.
- Pasangan dengan similarity tertinggi.

### 14.2 Data Mahasiswa

Menampilkan:

- NIM mahasiswa.
- Tipe algoritma.
- Kelengkapan Q1/Q2/Q3.
- Status validasi.
- Detail data mahasiswa.

### 14.3 Analisis Similarity

Menampilkan:

- Area upload notebook.
- Daftar file.
- Ringkasan validasi.
- Tombol mulai analisis.
- Progress bar.
- Tahapan pemrosesan.
- Status analisis.

### 14.4 Perbandingan Jawaban

Menampilkan:

- Tab A1 dan A2.
- Subtab Q1, Q2, dan Q3.
- Ranking pasangan.
- Filter dan pencarian.
- Skor similarity.
- Detail dua jawaban asli.

### 14.5 Tentang Penelitian

Menampilkan:

- Latar belakang penelitian.
- Penjelasan A1 dan A2.
- Penjelasan TF-IDF.
- Penjelasan Cosine Similarity.
- Konfigurasi analisis.
- Batasan interpretasi hasil.

## 15. Teknologi yang Digunakan

| Bagian             | Teknologi                        |
| ------------------ | -------------------------------- |
| Frontend           | React                            |
| Bahasa frontend    | TypeScript                       |
| Build tool         | Vite                             |
| Styling            | Tailwind CSS + Custom CSS        |
| State management   | React Context + Hooks            |
| Backend            | FastAPI                          |
| Bahasa backend     | Python                           |
| Data processing    | Pandas dan NumPy                 |
| Notebook parsing   | nbformat                         |
| Text vectorization | scikit-learn                     |
| Visualization      | Matplotlib dan Seaborn           |
| Database           | SQLite                           |
| ORM                | SQLModel                         |
| Database migration | Alembic                          |
| Frontend testing   | Vitest dan React Testing Library |
| Backend testing    | pytest                           |
| Dev orchestration  | concurrently                     |

Versi Python dan dependency final dipilih berdasarkan kompatibilitas library. Python 3.11 menjadi target awal yang perlu diverifikasi saat implementasi.

## 16. Penyimpanan Data

### 16.1 Database

SQLite menyimpan:

- Metadata dataset.
- Data mahasiswa.
- Relasi mahasiswa dan dataset.
- Kelengkapan jawaban.
- Riwayat analisis.
- Status analisis.
- Snapshot konfigurasi dan metadata.
- Referensi lokasi file hasil.

### 16.2 File Storage

Hasil analisis disimpan pada:

```text
storage/
└── analyses/
    └── {analysis_id}/
        ├── metadata.json
        ├── summary.json
        ├── statistics.csv
        ├── all_pairs.csv
        ├── charts/
        └── answers/
```

Path yang disimpan dalam database menggunakan path relatif terhadap direktori `storage/`.

### 16.3 Retensi

Hasil analisis dipertahankan sampai dosen menghapus riwayat secara manual.

File notebook sumber tidak disimpan permanen setelah proses ekstraksi dan analisis selesai.

## 17. Aturan Penghapusan Data

### 17.1 Penghapusan Dataset

Ketika dataset dihapus:

- Record dataset dihapus.
- Relasi dataset dan mahasiswa dihapus.
- Riwayat analisis tetap dipertahankan.
- Snapshot metadata analisis tetap tersedia.
- Folder hasil analisis tetap dipertahankan.

### 17.2 Penghapusan Analisis

Ketika riwayat analisis dihapus:

- Record analisis dihapus dari SQLite.
- Folder hasil pada `storage/analyses/{analysis_id}/` dihapus.
- File CSV, JSON, dan PNG terkait ikut dihapus.

## 18. Backup dan Restore

Aplikasi menyediakan fitur backup untuk mengarsipkan:

- Database SQLite.
- Direktori storage.
- Metadata backup dan versi aplikasi.

Backup dibuat dalam format ZIP.

Fitur restore menerima file ZIP yang telah divalidasi. Proses restore harus memastikan struktur arsip aman, tidak mengandung path traversal, dan tidak sedang ada analisis aktif.

## 19. Penanganan Kegagalan Analisis

Status analisis terdiri atas:

- `pending`
- `processing`
- `completed`
- `failed`

MVP menggunakan FastAPI BackgroundTasks yang berjalan dalam proses backend.

Jika aplikasi berhenti saat analisis berlangsung:

- Task tidak dilanjutkan otomatis.
- Record `pending` atau `processing` yang tertinggal ditandai sebagai `failed`/interrupted ketika aplikasi dimulai kembali.
- Dosen dapat menjalankan ulang analisis.

## 20. Kriteria Penerimaan Produk

Produk dinyatakan memenuhi kebutuhan MVP apabila:

1. Aplikasi dapat dijalankan secara lokal.
2. Aplikasi dapat menampilkan dataset penelitian yang tersedia.
3. Aplikasi dapat menerima beberapa notebook sekaligus.
4. Aplikasi dapat mengekstrak jawaban dari marker yang telah ditentukan.
5. Aplikasi dapat mengidentifikasi NIM dan tipe algoritma.
6. Aplikasi dapat menangani file invalid tanpa menghentikan seluruh batch.
7. Aplikasi menjalankan preprocessing sesuai konfigurasi penelitian.
8. Aplikasi menghasilkan TF-IDF dan Cosine Similarity.
9. Aplikasi memisahkan enam kelompok analisis dengan benar.
10. Aplikasi menghitung seluruh pasangan unik tanpa self-pair.
11. Aplikasi menampilkan statistik dan ranking.
12. Aplikasi menampilkan dua jawaban asli untuk setiap pasangan.
13. Aplikasi menyediakan ekspor CSV dan PNG.
14. Aplikasi menyimpan dan membuka riwayat analisis.
15. Aplikasi menerapkan aturan penghapusan dataset dan analisis dengan benar.
16. Aplikasi menyediakan backup dan restore.
17. Aplikasi menampilkan status dan error proses secara jelas.
18. Aplikasi tidak mengubah notebook maupun artefak penelitian yang sudah ada.

## 21. Risiko dan Mitigasi

| Risiko                             | Dampak                                     | Mitigasi                                                  |
| ---------------------------------- | ------------------------------------------ | --------------------------------------------------------- |
| Struktur notebook tidak seragam    | Ekstraksi gagal                            | Validasi per file dan marker.                             |
| NIM tidak ditemukan                | Identitas mahasiswa tidak dapat ditentukan | Gunakan fallback nama file; jika gagal, catat dan lewati. |
| Notebook duplikat                  | Data ganda                                 | Terapkan aturan unik NIM+tipe dalam dataset.              |
| Jawaban kosong                     | Kelompok analisis tidak lengkap            | Lewati soal kosong, proses soal lainnya.                  |
| Backend berhenti saat analisis     | Hasil tidak selesai                        | Tandai task interrupted dan sediakan rerun.               |
| File hasil terhapus                | Riwayat tidak dapat dibuka lengkap         | Validasi artefak dan tampilkan pesan error.               |
| Backup tidak konsisten             | Restore gagal                              | Gunakan snapshot database yang konsisten.                 |
| Interpretasi similarity berlebihan | Kesimpulan penelitian keliru               | Tampilkan batasan metode dan teks asli.                   |

## 22. Asumsi dan Batasan

1. SimComplexity merupakan aplikasi lokal untuk satu pengguna utama.
2. Tidak ada login pada MVP.
3. Notebook sumber tidak disimpan permanen.
4. Hasil analisis disimpan sampai dihapus manual.
5. Background task tidak bersifat durable dan tidak mendukung resume otomatis.
6. SQLite digunakan untuk kebutuhan lokal dan bukan untuk beban multi-user tinggi.
7. Hasil Cosine Similarity merupakan ukuran kemiripan tekstual, bukan penilaian kebenaran jawaban atau bukti plagiarisme.
8. Notebook dan direktori hasil penelitian yang sudah ada harus tetap dipertahankan tanpa modifikasi.

---

**Akhir Dokumen PRD.md**
