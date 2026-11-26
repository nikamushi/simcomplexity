# DESIGN.md

# SimComplexity — UI/UX Design Specification

## 1. Overview

SimComplexity adalah aplikasi web lokal untuk membantu dosen mengeksplorasi dan menganalisis kemiripan jawaban mahasiswa pada tugas algoritma menggunakan metode TF-IDF dan Cosine Similarity.

Antarmuka dirancang agar dosen dapat:

- Melihat ringkasan dataset dan hasil analisis.
- Mengelola dataset mahasiswa.
- Mengunggah beberapa file Jupyter Notebook (`.ipynb`).
- Memeriksa kelengkapan dan validitas jawaban.
- Menjalankan analisis similarity.
- Menemukan pasangan jawaban dengan nilai kemiripan tertinggi.
- Membandingkan dua jawaban mahasiswa secara langsung.
- Melihat visualisasi dan mengunduh laporan hasil analisis.

### Design direction

- **Product name:** SimComplexity
- **Design style:** Neon Psychedelic Neo-Brutalism
- **Visual direction:** Balanced Neon
- **Primary language:** Bahasa Indonesia
- **Target user:** Dosen
- **Platform:** Localhost web application
- **Primary device:** Desktop dan laptop
- **Supported devices:** Tablet dan smartphone

---

## 2. Design Principles

### 2.1 Data-first interface

Informasi hasil penelitian harus menjadi fokus utama antarmuka. Dashboard menampilkan statistik, grafik, dan pasangan jawaban dengan nilai similarity tertinggi tanpa mengharuskan pengguna membuka banyak halaman.

### 2.2 Clear information hierarchy

Informasi disusun berdasarkan tingkat kepentingannya:

1. Ringkasan dataset dan analisis.
2. Statistik similarity.
3. Visualisasi hasil.
4. Daftar pasangan jawaban.
5. Detail jawaban dan informasi pendukung.

### 2.3 Balanced Neon

Warna neon digunakan sebagai aksen visual, bukan sebagai warna latar seluruh aplikasi. Area konten utama tetap menggunakan warna netral agar tabel, angka, grafik, dan teks mudah dibaca.

### 2.4 Functional neo-brutalism

Gaya neo-brutalism diterapkan melalui:

- Border hitam yang tegas.
- Shadow hitam dengan offset tanpa blur.
- Bentuk komponen geometris.
- Tipografi heading yang tebal.
- Kontras warna yang jelas.
- Elemen dekoratif geometris berupa lingkaran dan segitiga.

Elemen dekoratif tidak boleh mengganggu keterbacaan atau fungsi aplikasi.

### 2.5 Consistency

Navigasi, istilah, warna, komponen, dan pola interaksi harus konsisten pada seluruh halaman.

---

## 3. Information Architecture

### 3.1 Main navigation

Aplikasi memiliki lima halaman utama:

| Halaman              | Tujuan                                                   |
| -------------------- | -------------------------------------------------------- |
| Dashboard            | Menampilkan ringkasan dataset dan hasil analisis         |
| Data Mahasiswa       | Mengelola dataset dan melihat data mahasiswa             |
| Analisis Similarity  | Mengunggah notebook dan menjalankan analisis             |
| Perbandingan Jawaban | Mengeksplorasi pasangan jawaban dan membandingkan isinya |
| Tentang Penelitian   | Menjelaskan metode dan konteks penelitian                |

### 3.2 Navigation structure

```text
SimComplexity
│
├── Dashboard
│   ├── Dataset Summary
│   ├── Similarity Statistics
│   ├── Similarity Charts
│   └── Highest Similarity Pairs
│
├── Data Mahasiswa
│   ├── Dataset List
│   ├── Dataset Detail
│   ├── Student Table
│   └── Student Detail
│
├── Analisis Similarity
│   ├── Dataset Selection
│   ├── Notebook Upload
│   ├── Validation Summary
│   ├── Analysis Configuration
│   └── Analysis Progress
│
├── Perbandingan Jawaban
│   ├── Analysis Selection
│   ├── Algorithm Type Tabs
│   ├── Question Tabs
│   ├── Similarity Ranking
│   └── Answer Comparison Detail
│
└── Tentang Penelitian
    ├── Research Background
    ├── Research Objectives
    ├── TF-IDF
    ├── Cosine Similarity
    └── Method Limitations
```

### 3.3 Global layout

Desktop menggunakan layout dengan sidebar yang dapat diciutkan.

```text
+-------------------------------------------------------+
| Sidebar       | Header                                |
|               |---------------------------------------|
| Logo          | Page Title                  Actions   |
|               |                                       |
| Dashboard     | Main Content                          |
| Data          |                                       |
| Analisis      |                                       |
| Perbandingan  |                                       |
| Penelitian    |                                       |
|               |                                       |
|               |                                       |
| Collapse      |                                       |
+-------------------------------------------------------+
```

Komponen global:

- Sidebar navigation.
- Header halaman.
- Breadcrumb jika diperlukan.
- Area konten utama.
- Toast notification.
- Modal konfirmasi.
- Loading indicator.

Pada perangkat mobile, sidebar berubah menjadi navigation drawer yang dibuka melalui tombol menu.

---

## 4. Page Design

## 4.1 Dashboard

### Purpose

Dashboard merupakan halaman utama setelah aplikasi dibuka. Halaman ini memberikan gambaran cepat mengenai dataset yang sedang dipilih dan hasil analisis yang tersedia.

### Layout

Urutan konten:

1. Page header.
2. Dataset selector.
3. Dataset summary cards.
4. Similarity statistics.
5. Similarity visualization.
6. Highest similarity pairs.
7. Recent analysis history.

### A. Page header

Menampilkan:

- Judul: Dashboard.
- Deskripsi singkat.
- Dataset yang sedang aktif.
- Tombol untuk menuju Analisis Similarity.

### B. Dataset summary

Tampilkan informasi:

- Jumlah file notebook.
- Jumlah mahasiswa.
- Jumlah mahasiswa A1.
- Jumlah mahasiswa A2.
- Jumlah jawaban yang berhasil diekstraksi.
- Jumlah masalah atau file yang dilewati.

Gunakan card dengan angka besar dan label yang jelas.

### C. Similarity statistics

Tampilkan statistik untuk enam kelompok analisis:

- A1_Q1
- A1_Q2
- A1_Q3
- A2_Q1
- A2_Q2
- A2_Q3

Statistik utama:

- Jumlah pasangan.
- Minimum similarity.
- Maksimum similarity.
- Rata-rata similarity.
- Median similarity.
- Standar deviasi.

Nilai similarity ditampilkan dalam format desimal dengan enam angka di belakang koma.

### D. Similarity visualization

Grafik ditampilkan dalam grid yang responsif.

Visualisasi yang dapat digunakan:

- Distribusi nilai similarity.
- Perbandingan rata-rata similarity antarpertanyaan.
- Perbandingan kelompok A1 dan A2.
- Visualisasi tambahan yang tersedia dari hasil penelitian.

Setiap grafik harus memiliki:

- Judul.
- Label sumbu.
- Keterangan satuan atau format nilai.
- Legend jika diperlukan.

Grafik dapat dibuka dalam tampilan lebih besar.

### E. Highest similarity pairs

Tampilkan pasangan jawaban dengan nilai similarity tertinggi untuk setiap kelompok.

Kolom tabel:

- Peringkat.
- NIM mahasiswa pertama.
- NIM mahasiswa kedua.
- Nilai similarity.
- Aksi detail.

Pengguna dapat memilih satu pasangan untuk membuka halaman Perbandingan Jawaban pada pasangan tersebut.

### F. Recent analysis history

Tampilkan riwayat analisis terbaru dengan informasi:

- Nama dataset.
- Waktu analisis.
- Jumlah mahasiswa.
- Status analisis.
- Aksi untuk membuka hasil.

### Empty state

Jika belum ada dataset atau hasil analisis:

- Tampilkan ilustrasi sederhana.
- Berikan penjelasan bahwa belum ada hasil yang tersedia.
- Sediakan tombol untuk mengunggah notebook atau memilih dataset yang sudah tersedia.

---

## 4.2 Data Mahasiswa

### Purpose

Halaman ini digunakan untuk melihat dataset, daftar mahasiswa, dan kelengkapan jawaban yang berhasil diekstraksi.

### Layout

```text
+-------------------------------------------------------+
| Data Mahasiswa                                        |
| Kelola dataset dan data mahasiswa                     |
|                                                       |
| [Dataset Selector]                 [Tambah Dataset]   |
|                                                       |
| Dataset Summary                                       |
| [Files] [Students] [A1] [A2] [Issues]                 |
|                                                       |
| Search [________]   Filter [Tipe] [Kelengkapan]       |
|                                                       |
| Student Table                                         |
| NIM | Tipe | Q1 | Q2 | Q3 | Status | Detail           |
| ...                                                   |
+-------------------------------------------------------+
```

### A. Dataset selector

Pengguna dapat memilih dataset yang ingin dilihat.

Informasi dataset:

- Nama dataset.
- Waktu dibuat.
- Jumlah file.
- Jumlah mahasiswa.
- Jumlah mahasiswa A1 dan A2.

### B. Dataset summary

Menampilkan:

- Total file notebook.
- Total mahasiswa.
- Distribusi A1 dan A2.
- Jumlah jawaban lengkap.
- Jumlah jawaban tidak lengkap.
- Jumlah file bermasalah.

### C. Student table

Kolom utama:

| Kolom       | Keterangan                    |
| ----------- | ----------------------------- |
| NIM         | Nomor induk mahasiswa         |
| Tipe        | A1 atau A2                    |
| Q1          | Status jawaban                |
| Q2          | Status jawaban                |
| Q3          | Status jawaban                |
| Kelengkapan | Ringkasan kelengkapan jawaban |
| Aksi        | Membuka detail mahasiswa      |

Status jawaban menggunakan label teks yang mudah dipahami, misalnya:

- Tersedia.
- Kosong.
- Tidak ditemukan.
- Bermasalah.

### D. Search and filters

Fitur:

- Pencarian berdasarkan NIM.
- Filter berdasarkan tipe A1/A2.
- Filter berdasarkan kelengkapan jawaban.
- Tombol reset filter.

Filter diterapkan secara langsung tanpa harus berpindah halaman.

### E. Student detail

Saat mahasiswa dipilih, tampilkan detail dalam panel samping pada desktop atau halaman detail pada mobile.

Informasi:

- NIM.
- Tipe tugas.
- Nama file sumber.
- Status ekstraksi.
- Jawaban Q1.
- Jawaban Q2.
- Jawaban Q3.

Jawaban ditampilkan sebagai teks asli hasil ekstraksi, bukan hanya hasil preprocessing.

### F. Dataset deletion

Penghapusan dataset harus menggunakan dialog konfirmasi.

Dialog menjelaskan bahwa:

- Data keanggotaan mahasiswa pada dataset akan dihapus.
- Riwayat analisis yang sudah dibuat tetap tersedia.
- Snapshot metadata dataset pada riwayat analisis tetap dipertahankan.

---

## 4.3 Analisis Similarity

### Purpose

Halaman ini digunakan untuk mengunggah notebook, memvalidasi data, dan menjalankan proses analisis similarity.

### Layout

Halaman disusun sebagai alur bertahap.

```text
+-------------------------------------------------------+
| Analisis Similarity                                   |
|                                                       |
| Step 1: Dataset                                       |
| [Pilih dataset yang tersedia]                         |
|                                                       |
| Step 2: Upload Notebook                               |
| +---------------------------------------------------+ |
| |                                                   | |
| |       Drag and drop file .ipynb                   | |
| |       atau pilih file                             | |
| |                                                   | |
| +---------------------------------------------------+ |
|                                                       |
| Uploaded Files                                        |
| File A1 ...                                           |
| File A2 ...                                           |
|                                                       |
| Step 3: Validation Summary                            |
| Total files | Valid | Skipped | Issues                |
|                                                       |
| Issue List                                            |
|                                                       |
| [Mulai Analisis]                                      |
+-------------------------------------------------------+
```

### A. Dataset selection

Pengguna dapat:

- Memilih dataset yang sudah tersimpan.
- Membuat dataset baru dengan mengunggah notebook.

Satu sesi analisis hanya menggunakan satu dataset.

### B. Notebook upload

Mendukung:

- Drag and drop.
- File picker.
- Multiple file upload.
- Format `.ipynb`.

Setiap file yang diunggah ditampilkan dalam daftar.

Informasi file:

- Nama file.
- Ukuran file jika tersedia.
- Status upload.
- Status validasi.
- Pesan kesalahan jika ada.

### C. Validation summary

Sebelum analisis dimulai, tampilkan ringkasan:

- Jumlah file yang diunggah.
- Jumlah file valid.
- Jumlah mahasiswa yang teridentifikasi.
- Distribusi A1 dan A2.
- Jumlah jawaban yang berhasil diekstraksi.
- Jumlah jawaban kosong.
- Jumlah file yang dilewati.
- Jumlah masalah validasi.

### D. Validation issue list

Masalah ditampilkan dalam daftar yang dapat diperluas.

Contoh:

- NIM tidak ditemukan.
- Format notebook tidak valid.
- Marker jawaban tidak ditemukan.
- Jawaban kosong.
- File duplikat.
- Tipe notebook tidak dapat diidentifikasi.

File atau jawaban yang bermasalah dilewati sesuai aturan pemrosesan. Masalah pada satu file tidak boleh menghentikan pemrosesan file lain yang valid.

### E. Analysis execution

Sediakan tombol **Mulai Analisis** setelah validasi selesai dan terdapat data valid yang dapat diproses.

Sebelum memulai, tampilkan konfirmasi singkat berisi:

- Dataset yang digunakan.
- Jumlah mahasiswa.
- Jumlah kelompok yang akan dianalisis.
- Jumlah dokumen jawaban yang tersedia.

### F. Analysis progress

Saat analisis berjalan, tampilkan:

- Progress bar.
- Persentase penyelesaian.
- Tahapan yang sedang berjalan.
- Status proses.
- Informasi singkat mengenai aktivitas saat ini.

Tahapan proses:

1. Membaca notebook.
2. Mengekstraksi jawaban.
3. Melakukan preprocessing.
4. Membentuk matriks TF-IDF.
5. Menghitung Cosine Similarity.
6. Menghitung statistik dan ranking.
7. Membuat visualisasi.
8. Menyimpan hasil analisis.

Status analisis:

- Pending.
- Processing.
- Completed.
- Failed.

Status diperbarui melalui polling berkala ke backend.

Jika proses gagal, tampilkan pesan kesalahan dan tombol untuk menjalankan ulang analisis.

### G. Analysis completion

Setelah berhasil, tampilkan:

- Ringkasan hasil analisis.
- Jumlah pasangan yang dihitung.
- Jumlah kelompok yang berhasil diproses.
- Tombol menuju Dashboard.
- Tombol menuju Perbandingan Jawaban.

---

## 4.4 Perbandingan Jawaban

### Purpose

Halaman ini merupakan area utama untuk mengeksplorasi pasangan jawaban berdasarkan nilai Cosine Similarity.

Pengguna dapat menemukan pasangan dengan nilai similarity tinggi dan memeriksa isi kedua jawaban secara langsung.

### Layout

```text
+-------------------------------------------------------+
| Perbandingan Jawaban                                  |
|                                                       |
| Analysis Selector                                     |
| [Pilih riwayat analisis]                              |
|                                                       |
| Algorithm Type                                        |
| [ A1 ] [ A2 ]                                         |
|                                                       |
| Question                                              |
| [ Q1 ] [ Q2 ] [ Q3 ]                                  |
|                                                       |
| Search [________]  Sort [Similarity]  Filter [...]    |
|                                                       |
| Similarity Ranking                                    |
| Rank | NIM 1 | NIM 2 | Similarity | Detail             |
|                                                       |
| Selected Pair Detail                                  |
| +----------------------+----------------------------+ |
| | Student 1            | Student 2                  | |
| | NIM                  | NIM                        | |
| | Similarity           | Similarity                 | |
| | Original Answer      | Original Answer            | |
| +----------------------+----------------------------+ |
+-------------------------------------------------------+
```

### A. Analysis selector

Pengguna dapat memilih riwayat analisis yang ingin dieksplorasi.

Hanya hasil analisis berstatus completed yang dapat dipilih.

### B. Algorithm type tabs

Tampilkan dua tab utama:

- A1 — Brute Force.
- A2 — Greedy.

### C. Question tabs

Setiap tipe memiliki tiga tab:

- Q1 — Teori.
- Q2 — Implementasi algoritma.
- Q3 — Analisis kompleksitas.

Kombinasi kelompok yang diperbolehkan:

- A1_Q1.
- A1_Q2.
- A1_Q3.
- A2_Q1.
- A2_Q2.
- A2_Q3.

Perbandingan lintas tipe algoritma atau lintas pertanyaan tidak diperbolehkan.

### D. Similarity ranking table

Tampilkan seluruh pasangan mahasiswa dalam kelompok terpilih.

Kolom:

- Ranking.
- NIM mahasiswa pertama.
- NIM mahasiswa kedua.
- Nilai similarity.
- Aksi detail.

Ketentuan:

- Default sorting berdasarkan similarity tertinggi.
- Pengguna dapat mengubah urutan sorting.
- Pencarian berdasarkan NIM.
- Pagination untuk dataset besar.
- Nilai similarity ditampilkan sebagai angka desimal.
- Nilai similarity dapat disertai progress bar untuk membantu pembacaan visual.

Tidak menggunakan kategori seperti rendah, sedang, atau tinggi karena penelitian tidak menetapkan threshold klasifikasi.

### E. Answer comparison detail

Saat satu pasangan dipilih, tampilkan dua jawaban secara berdampingan pada desktop.

Informasi:

- NIM mahasiswa pertama.
- NIM mahasiswa kedua.
- Tipe algoritma.
- Nomor pertanyaan.
- Nilai Cosine Similarity.
- Jawaban asli mahasiswa pertama.
- Jawaban asli mahasiswa kedua.

Kedua jawaban harus ditampilkan secara utuh dan dapat di-scroll jika panjang.

Pada mobile, kedua jawaban ditampilkan secara vertikal.

### F. Comparison interaction

- Memilih baris tabel membuka detail pasangan.
- Memilih pasangan lain memperbarui panel detail.
- Tombol kembali atau tutup mengembalikan fokus ke tabel.
- Filter dan sorting tidak mengubah nilai similarity yang tersimpan.

---

## 4.5 Tentang Penelitian

### Purpose

Halaman ini menjelaskan konteks penelitian dan metode yang digunakan agar pengguna memahami arti hasil analisis.

### Sections

#### A. Research overview

Menjelaskan bahwa aplikasi dikembangkan untuk mengeksplorasi kemiripan jawaban mahasiswa pada tugas algoritma.

#### B. Research objectives

Menjelaskan tujuan penggunaan TF-IDF dan Cosine Similarity untuk mengukur kemiripan teks jawaban.

#### C. TF-IDF

Menjelaskan secara ringkas:

- Term Frequency.
- Inverse Document Frequency.
- Pembentukan representasi vektor dokumen.
- Konfigurasi preprocessing dan tokenisasi yang digunakan.

#### D. Cosine Similarity

Menjelaskan pengukuran kemiripan berdasarkan sudut antara dua vektor dokumen.

Nilai yang ditampilkan merupakan skor numerik Cosine Similarity.

#### E. Research groups

Menjelaskan pembagian data:

- A1: Brute Force.
- A2: Greedy.
- Q1: Pertanyaan teori.
- Q2: Implementasi algoritma.
- Q3: Analisis kompleksitas.

#### F. Method limitations

Tampilkan batasan interpretasi:

- Similarity bukan ukuran kebenaran jawaban.
- Similarity bukan bukti plagiarisme.
- TF-IDF berbasis representasi kata dan n-gram, bukan pemahaman semantik penuh.
- Kemiripan teks tidak selalu berarti kesamaan proses berpikir atau sumber jawaban.
- Perbedaan istilah atau urutan rute dapat memengaruhi representasi teks dan skor similarity.

---

## 5. Responsive Design

Aplikasi harus dapat digunakan pada desktop, tablet, dan smartphone.

### 5.1 Desktop

Karakteristik:

- Sidebar tetap di sisi kiri dan dapat diciutkan.
- Konten menggunakan beberapa kolom.
- Dashboard menampilkan beberapa card dalam satu baris.
- Tabel menampilkan seluruh kolom penting.
- Perbandingan jawaban menggunakan dua kolom.
- Grafik ditampilkan dalam grid.

### 5.2 Tablet

Karakteristik:

- Sidebar dapat diciutkan atau berubah menjadi drawer.
- Card dashboard menggunakan dua kolom jika ruang mencukupi.
- Grafik menggunakan dua kolom atau satu kolom sesuai lebar layar.
- Tabel dapat menggunakan horizontal scrolling.
- Panel detail dapat menggunakan layout satu kolom.

### 5.3 Mobile

Karakteristik:

- Sidebar berubah menjadi navigation drawer.
- Konten menggunakan satu kolom.
- Card statistik disusun vertikal atau dua kolom jika cukup.
- Grafik ditampilkan satu per baris.
- Tabel menampilkan kolom terpenting dan mendukung pemilihan baris untuk melihat detail.
- Perbandingan jawaban ditampilkan secara vertikal.
- Tombol aksi utama mudah dijangkau.
- Tidak boleh ada horizontal overflow pada keseluruhan halaman.

### 5.4 Responsive behavior summary

| Elemen            | Desktop             | Tablet             | Mobile                     |
| ----------------- | ------------------- | ------------------ | -------------------------- |
| Sidebar           | Collapsible sidebar | Collapsible/drawer | Navigation drawer          |
| Dashboard cards   | Multi-column        | 2 columns          | 1–2 columns                |
| Charts            | Grid                | 1–2 columns        | 1 column                   |
| Data table        | Full table          | Scrollable table   | Important columns + detail |
| Answer comparison | 2 columns           | 2 or 1 column      | 1 column                   |
| Dialog            | Centered modal      | Centered modal     | Near full-width            |

---

## 6. Interaction Patterns

### 6.1 Navigation

- Sidebar digunakan untuk berpindah halaman.
- Halaman aktif memiliki penanda visual yang jelas.
- Sidebar dapat diciutkan tanpa menghilangkan akses ke navigasi.
- Mobile menggunakan drawer.

### 6.2 Search and filtering

- Filter diperbarui secara langsung.
- Pengguna dapat menghapus seluruh filter melalui tombol Reset.
- Kondisi filter tetap konsisten selama pengguna berada pada halaman yang sama.

### 6.3 Sorting

- Sorting dapat dilakukan pada kolom yang relevan.
- Urutan default ranking similarity adalah descending.
- Indikator sorting harus terlihat.

### 6.4 Modal and confirmation

Modal digunakan untuk:

- Konfirmasi penghapusan dataset.
- Konfirmasi penghapusan riwayat analisis.
- Konfirmasi tindakan penting lainnya.

Modal harus menjelaskan konsekuensi tindakan secara jelas.

### 6.5 Toast notification

Toast digunakan untuk informasi singkat, misalnya:

- Dataset berhasil dibuat.
- Analisis berhasil disimpan.
- File berhasil diunggah.
- Hasil berhasil diunduh.

Toast tidak digunakan sebagai satu-satunya tempat untuk menampilkan error yang membutuhkan tindakan pengguna.

### 6.6 Inline alert

Inline alert digunakan untuk:

- Validasi upload gagal.
- Dataset tidak memiliki jawaban valid.
- Analisis gagal.
- File hasil tidak ditemukan.
- Terjadi masalah ketika membuka detail pasangan.

Alert harus memberikan penjelasan dan tindakan lanjutan jika tersedia.

---

## 7. Loading, Empty, and Error States

### 7.1 Loading state

Gunakan loading indicator ketika:

- Memuat dashboard.
- Membuka daftar mahasiswa.
- Mengambil ranking similarity.
- Membuka detail perbandingan.
- Memuat visualisasi.

Untuk proses analisis, gunakan progress bar dan informasi tahap pemrosesan.

### 7.2 Empty state

Setiap halaman yang dapat menampilkan data harus memiliki empty state.

Contoh:

- Belum ada dataset.
- Belum ada riwayat analisis.
- Tidak ada mahasiswa yang sesuai filter.
- Tidak ada pasangan pada kelompok yang dipilih.
- Tidak ada jawaban yang berhasil diekstraksi.

Empty state berisi:

- Ilustrasi sederhana.
- Judul singkat.
- Penjelasan.
- Aksi yang relevan jika tersedia.

### 7.3 Error state

Error harus ditampilkan dekat dengan area yang mengalami masalah.

Contoh:

- Gagal membaca notebook.
- Format file tidak didukung.
- NIM tidak ditemukan.
- Hasil analisis tidak tersedia.
- Gagal memuat visualisasi.
- Backend tidak dapat dihubungi.

Pesan error menggunakan Bahasa Indonesia yang jelas dan tidak menampilkan stack trace teknis kepada pengguna umum.

Detail teknis tetap dapat dicatat pada log backend.

---

## 8. Accessibility and Usability

Ketentuan:

- Semua tombol memiliki label yang jelas.
- Semua input memiliki label.
- Elemen interaktif dapat digunakan dengan keyboard.
- Fokus keyboard harus terlihat.
- Warna bukan satu-satunya penanda status.
- Kontras teks dan latar harus memadai.
- Ukuran teks tabel tetap terbaca.
- Grafik memiliki judul dan label sumbu.
- Informasi similarity harus tersedia dalam bentuk angka, bukan hanya progress bar atau warna.
- Jangan menggunakan teks magenta kecil di atas latar hijau neon.
- Dekorasi geometris tidak boleh menghalangi konten.

---

## 9. Data Presentation Rules

### 9.1 Similarity values

- Gunakan format desimal.
- Tampilkan enam angka di belakang koma pada detail statistik.
- Nilai ranking dapat menggunakan format yang konsisten dan mudah dibaca.
- Jangan mengubah nilai asli hasil perhitungan hanya untuk kebutuhan visual.

### 9.2 Student identity

- NIM digunakan sebagai identitas yang terlihat pada UI.
- Jangan menampilkan identitas mahasiswa selain informasi yang memang diperlukan untuk analisis.
- Jika NIM tidak tersedia, data terkait harus ditandai sebagai masalah validasi.

### 9.3 Answer content

- Tampilkan jawaban asli pada halaman perbandingan.
- Jangan mengganti jawaban asli dengan token preprocessing.
- Pertahankan line break dan struktur teks sejauh memungkinkan.
- Teks panjang harus dapat di-scroll tanpa merusak layout.

### 9.4 Charts

- Gunakan format angka yang konsisten.
- Pastikan label grafik terbaca.
- Hindari penggunaan warna neon berlebihan.
- Jangan menggunakan grafik untuk menyiratkan hubungan sebab-akibat yang tidak diuji dalam penelitian.

---

## 10. Design Acceptance Criteria

Desain dianggap memenuhi kebutuhan apabila:

1. Pengguna dapat berpindah ke lima halaman utama melalui navigasi.
2. Dashboard menampilkan ringkasan dataset dan hasil analisis.
3. Data Mahasiswa dapat menampilkan daftar dan detail mahasiswa.
4. Pengguna dapat mengunggah beberapa notebook `.ipynb`.
5. Ringkasan validasi muncul sebelum analisis dijalankan.
6. Masalah pada file tertentu tidak menghentikan pemrosesan file valid lainnya.
7. Progress analisis menampilkan persentase dan tahap pemrosesan.
8. Perbandingan jawaban hanya mengizinkan kelompok A1/A2 dan Q1/Q2/Q3 yang sesuai.
9. Ranking pasangan dapat diurutkan berdasarkan similarity.
10. Detail perbandingan menampilkan dua jawaban asli.
11. Pengguna dapat mengunduh hasil analisis melalui kontrol yang tersedia.
12. Layout tetap dapat digunakan pada desktop, tablet, dan mobile.
13. Loading, empty, dan error state tersedia.
14. Desain tetap mengutamakan keterbacaan meskipun menggunakan aksen neon.

---

## 11. Related Documents

Dokumen yang berkaitan:

- `PRD.md` — Product requirements dan ruang lingkup aplikasi.
- `DesignSystem.md` — Warna, tipografi, komponen, dan design tokens.
- `Architecture.md` — Arsitektur frontend dan backend.
- `Database.md` — Struktur database dan relasi data.
- `UML.md` — Diagram sistem dan alur proses.

Dokumen ini menjadi acuan desain UI/UX SimComplexity dan harus konsisten dengan kebutuhan fungsional pada PRD serta implementasi teknis pada Architecture.md.
