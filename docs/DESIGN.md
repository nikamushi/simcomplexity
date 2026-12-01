# DESIGN.md — SimComplexity

## 1. Design Overview

SimComplexity menggunakan pendekatan visual **Neon Psychedelic Neo-Brutalism** dengan karakteristik warna neon yang kuat, kontras tinggi, elemen geometris, border tebal, dan hard shadow.

Desain mengutamakan tampilan yang berani dan ekspresif, tetapi tetap mempertahankan keterbacaan data akademik seperti tabel similarity, statistik, ranking, dan perbandingan jawaban mahasiswa.

### 1.1 Design Principles

1. **Bold and Expressive:** menggunakan warna neon dan elemen visual yang kuat.
2. **Data First:** informasi hasil analisis harus mudah dibaca dan dipahami.
3. **Clear Hierarchy:** warna, ukuran teks, dan komponen membentuk hierarki visual yang jelas.
4. **Neo-Brutalism:** menggunakan border tebal, bayangan keras, dan bentuk geometris.
5. **Functional Simplicity:** tampilan menarik tanpa mengganggu fungsi utama aplikasi.
6. **Responsive:** antarmuka dapat digunakan pada desktop, tablet, dan perangkat mobile.

---

## 2. Color Direction

Palet warna SimComplexity menggunakan tiga warna utama dengan peran yang berbeda.

| Peran      | Nama Warna       | HEX       |
| ---------- | ---------------- | --------- |
| Background | Neon Green       | `#01FF06` |
| Primary    | Electric Magenta | `#FE02FC` |
| Secondary  | Electric Blue    | `#0001FB` |
| Support    | Warm Ivory       | `#F5F0E8` |
| Support    | White            | `#FFFFFF` |
| Support    | Ink Black        | `#111111` |
| Support    | Muted Grey       | `#777777` |

### 2.1 Aturan Penggunaan Warna

- Neon Green menjadi warna background utama aplikasi.
- Electric Magenta menjadi warna primary untuk tombol utama, aksi penting, dan highlight.
- Electric Blue menjadi warna secondary untuk aksi alternatif, navigasi sekunder, dan elemen pembeda.
- Warm Ivory dan White digunakan sebagai background kartu, panel, tabel, dan area konten.
- Ink Black digunakan untuk teks utama, border, dan hard shadow.
- Muted Grey digunakan untuk teks pendukung dan informasi sekunder.

Warna utama harus digunakan secara konsisten berdasarkan perannya, bukan sekadar dekorasi.

---

## 3. Visual Style

### 3.1 Neo-Brutalism

Karakteristik visual yang digunakan:

- Border hitam tebal sekitar 2–3 px.
- Hard shadow berwarna hitam tanpa blur.
- Bentuk kartu dengan sudut sedikit membulat.
- Tombol dengan warna solid dan kontras tinggi.
- Tipografi sans-serif tebal untuk heading.
- Elemen geometris sebagai dekorasi visual.

### 3.2 Neon Psychedelic

Elemen neon digunakan untuk memberikan identitas visual yang khas:

- Neon Green sebagai latar utama.
- Electric Magenta sebagai aksen dominan pada aksi utama.
- Electric Blue sebagai aksen sekunder.
- Bentuk lingkaran, segitiga, dan pola geometris.
- Kontras warna yang kuat tetapi tetap memperhatikan keterbacaan.

### 3.3 Content Surface

Walaupun background utama menggunakan Neon Green, area yang berisi informasi harus menggunakan warna support.

Contoh:

- Kartu statistik menggunakan White.
- Panel tabel menggunakan White atau Warm Ivory.
- Area detail jawaban menggunakan White.
- Panel informasi tambahan menggunakan Warm Ivory.
- Border dan bayangan menggunakan Ink Black.

Pendekatan ini menjaga agar tampilan tetap ekspresif tanpa mengorbankan kenyamanan membaca.

---

## 4. Layout Structure

Aplikasi menggunakan layout dashboard dengan sidebar dan area konten utama.

### 4.1 Sidebar

- Berada di sisi kiri pada desktop.
- Dapat diperluas dan diciutkan.
- Menggunakan background Neon Green atau surface support sesuai kebutuhan kontras.
- Menu aktif menggunakan Electric Magenta.
- Aksen navigasi sekunder dapat menggunakan Electric Blue.
- Pada mobile, sidebar berubah menjadi drawer.

### 4.2 Main Content

- Menggunakan Neon Green sebagai background utama.
- Konten disusun dalam kartu dan panel berwarna White atau Warm Ivory.
- Memiliki jarak antarkomponen yang konsisten.
- Informasi penting ditempatkan pada area paling atas.

### 4.3 Responsive Layout

| Perangkat | Layout                                   |
| --------- | ---------------------------------------- |
| Desktop   | Sidebar permanen dan konten multi-kolom  |
| Tablet    | Sidebar collapsible dan konten fleksibel |
| Mobile    | Sidebar drawer dan konten satu kolom     |

---

## 5. Page Design

### 5.1 Dashboard

**Tujuan:** Memberikan ringkasan hasil analisis secara cepat.

Susunan:

1. Header halaman dan informasi dataset aktif.
2. Ringkasan jumlah mahasiswa dan dokumen jawaban.
3. Statistik similarity.
4. Grafik distribusi similarity.
5. Perbandingan rata-rata similarity A1 dan A2.
6. Daftar pasangan dengan similarity tertinggi.

Gaya visual:

- Background Neon Green.
- Kartu statistik White dengan border hitam.
- Angka statistik besar dan tebal.
- Highlight angka atau aksi penting menggunakan Magenta.
- Grafik menggunakan warna Magenta dan Blue dengan label yang jelas.

### 5.2 Data Mahasiswa

**Tujuan:** Menampilkan informasi mahasiswa dan kelengkapan jawaban.

Komponen:

- Tabel mahasiswa.
- Pencarian berdasarkan NIM.
- Filter tipe A1/A2.
- Informasi kelengkapan Q1, Q2, dan Q3.
- Panel detail mahasiswa.

Gaya visual:

- Tabel menggunakan surface White.
- Header tabel menggunakan Ink Black atau warna support.
- Indikator tipe A1/A2 menggunakan Magenta dan Blue.
- Informasi kelengkapan ditampilkan secara jelas.

### 5.3 Analisis Similarity

**Tujuan:** Menampilkan hasil perhitungan kemiripan jawaban.

Komponen:

- Pemilihan tipe A1 atau A2.
- Tab Q1, Q2, dan Q3.
- Tabel ranking pasangan.
- Nilai similarity.
- Filter dan pencarian.
- Informasi jumlah pasangan.

Gaya visual:

- Tab aktif menggunakan Electric Magenta.
- Tab alternatif menggunakan Electric Blue.
- Tabel menggunakan White.
- Nilai similarity ditampilkan sebagai angka dan progress bar.
- Tidak menggunakan kategori warna untuk mengartikan nilai sebagai benar, salah, atau plagiarisme.

### 5.4 Perbandingan Jawaban

**Tujuan:** Membantu dosen membaca dua jawaban yang membentuk satu pasangan similarity.

Komponen:

- Informasi NIM mahasiswa pertama.
- Informasi NIM mahasiswa kedua.
- Nilai similarity.
- Dua panel jawaban asli.
- Navigasi kembali ke tabel ranking.

Gaya visual:

- Dua panel White dengan border hitam.
- Header panel menggunakan aksen Magenta dan Blue.
- Teks jawaban menggunakan Ink Black.
- Layout dua kolom pada desktop dan satu kolom pada mobile.

### 5.5 Tentang Penelitian

**Tujuan:** Menjelaskan konteks penelitian dan metode yang digunakan.

Komponen:

- Latar belakang penelitian.
- Tujuan penelitian.
- Penjelasan A1 dan A2.
- Penjelasan TF-IDF.
- Penjelasan Cosine Similarity.
- Batasan interpretasi hasil.

Gaya visual:

- Panel informasi menggunakan White atau Warm Ivory.
- Heading menggunakan tipografi tebal.
- Elemen dekoratif menggunakan warna primary dan secondary.

---

## 6. Upload and Processing Experience

### 6.1 Upload Notebook

Fitur upload menggunakan area drag-and-drop.

Komponen:

- Area drag-and-drop.
- Tombol pilih file.
- Daftar file yang dipilih.
- Informasi format `.ipynb`.
- Status validasi setiap file.
- Ringkasan dataset sebelum analisis.

### 6.2 Processing Status

Selama analisis berlangsung, sistem menampilkan:

- Progress bar.
- Persentase penyelesaian.
- Tahapan yang sedang berjalan.
- Status pemrosesan.
- Informasi file yang bermasalah.

Warna:

- Magenta untuk progress utama.
- Blue untuk informasi tahap sekunder.
- Neon Green untuk latar utama.
- Warna support untuk panel informasi.

---

## 7. Interaction Design

### 7.1 Button

- Primary button: Electric Magenta dengan teks Ink Black.
- Secondary button: Electric Blue dengan teks White.
- Tertiary button: White atau Warm Ivory dengan border Ink Black.
- Disabled button: Muted Grey dengan kontras yang cukup.

### 7.2 Card

- Background White atau Warm Ivory.
- Border Ink Black sekitar 2–3 px.
- Hard shadow tanpa blur.
- Padding konsisten.

### 7.3 Tabs

- Tab aktif menggunakan Electric Magenta.
- Tab tidak aktif menggunakan surface support.
- Aksen Electric Blue dapat digunakan untuk variasi navigasi sekunder.

### 7.4 Feedback

- Toast untuk notifikasi singkat.
- Inline alert untuk kesalahan yang memerlukan tindakan.
- Progress indicator untuk proses analisis.
- Empty state untuk halaman tanpa data.

---

## 8. Data Visualization

Visualisasi harus mengutamakan keterbacaan.

Aturan:

- Gunakan Magenta dan Blue sebagai warna seri utama.
- Gunakan Ink Black untuk teks dan label.
- Gunakan garis bantu yang tidak terlalu dominan.
- Pastikan legenda dan sumbu mudah dibaca.
- Hindari penggunaan warna neon sebagai latar area grafik.
- Jangan menggunakan warna untuk menyimpulkan bahwa nilai similarity tertentu membuktikan plagiarisme.

---

## 9. Accessibility and Readability

- Gunakan teks Ink Black pada Neon Green, Magenta, White, dan Warm Ivory.
- Gunakan teks White pada Electric Blue.
- Hindari teks kecil berwarna Magenta atau Blue di atas Neon Green.
- Pastikan ukuran teks isi nyaman dibaca.
- Gunakan ikon dan label bersama warna agar informasi tidak hanya bergantung pada warna.
- Pertahankan fokus keyboard yang terlihat.
- Gunakan kontras yang memadai pada tombol dan komponen interaktif.

---

## 10. Design Summary

SimComplexity menggabungkan Neon Psychedelic dan Neo-Brutalism melalui identitas warna yang kuat dan struktur antarmuka yang terorganisasi.

Hierarki visual utama:

1. Neon Green sebagai background utama.
2. Electric Magenta sebagai primary.
3. Electric Blue sebagai secondary.
4. Warm Ivory, White, Ink Black, dan Muted Grey sebagai warna support.

Kombinasi ini menjadi identitas visual utama SimComplexity, sementara area data tetap menggunakan surface yang netral agar hasil analisis mudah dibaca.
