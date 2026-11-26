# DesignSystem.md

# SimComplexity — Design System

## 1. Overview

Design System SimComplexity mendefinisikan standar visual dan komponen antarmuka yang digunakan di seluruh aplikasi.

Design system ini mengadopsi gaya **Neon Psychedelic Neo-Brutalism** dengan pendekatan **Balanced Neon**.

Karakter visual yang ingin dicapai:

- Berani dan ekspresif melalui warna neon.
- Tegas melalui border hitam dan hard shadow.
- Modern melalui komposisi geometris.
- Terstruktur dan informatif untuk kebutuhan analisis data.
- Tetap nyaman dibaca dalam penggunaan jangka panjang.

### 1.1 Design principles

1. **Bold but readable:** elemen visual kuat tanpa mengorbankan keterbacaan.
2. **Balanced neon:** neon sebagai aksen, bukan latar dominan.
3. **Consistent components:** setiap halaman menggunakan aturan komponen yang sama.
4. **Data clarity:** angka, tabel, grafik, dan teks menjadi prioritas.
5. **Functional decoration:** elemen dekoratif tidak boleh mengganggu interaksi.

---

## 2. Color Palette

### 2.1 Primary colors

| Token            | Hex       | RGB         | Penggunaan                               |
| ---------------- | --------- | ----------- | ---------------------------------------- |
| Neon Green       | `#01FF06` | 1, 255, 6   | Aksen utama, highlight, elemen identitas |
| Electric Magenta | `#FE02FC` | 254, 2, 252 | Aksen sekunder, lingkaran, dekorasi      |
| Electric Blue    | `#0001FB` | 0, 1, 251   | Aksen interaksi, tombol utama, segitiga  |

Ketiga warna tersebut merupakan identitas visual utama SimComplexity.

### 2.2 Neutral colors

| Token      | Hex       | Penggunaan                            |
| ---------- | --------- | ------------------------------------- |
| Warm Ivory | `#F5F0E8` | Background utama aplikasi             |
| White      | `#FFFFFF` | Card dan panel konten                 |
| Ink Black  | `#111111` | Teks utama, border, shadow            |
| Muted Grey | `#777777` | Teks sekunder dan informasi pendukung |

### 2.3 Semantic colors

Warna semantic digunakan untuk menunjukkan status sistem.

| Token   | Hex       | Penggunaan              |
| ------- | --------- | ----------------------- |
| Success | `#15803D` | Proses berhasil         |
| Warning | `#B45309` | Peringatan              |
| Error   | `#B91C1C` | Kesalahan dan kegagalan |
| Info    | `#1D4ED8` | Informasi umum          |

Warna semantic tidak menggantikan warna identitas utama.

### 2.4 Color usage rules

- Warm Ivory digunakan sebagai background utama.
- White digunakan untuk card, tabel, modal, dan panel.
- Ink Black digunakan untuk teks utama dan border.
- Neon Green digunakan sebagai aksen visual dan highlight.
- Electric Magenta digunakan untuk elemen dekoratif dan aksen sekunder.
- Electric Blue digunakan untuk tombol utama dan elemen interaktif tertentu.
- Semantic colors hanya digunakan untuk status yang sesuai.
- Jangan menggunakan teks kecil berwarna magenta di atas latar hijau neon.
- Jangan menggunakan tiga warna neon secara bersamaan pada satu komponen kecil.
- Pastikan kontras teks tetap memadai.

### 2.5 Suggested color tokens

```css
:root {
  /* Brand */
  --color-neon-green: #01ff06;
  --color-electric-magenta: #fe02fc;
  --color-electric-blue: #0001fb;

  /* Neutral */
  --color-warm-ivory: #f5f0e8;
  --color-white: #ffffff;
  --color-ink-black: #111111;
  --color-muted-grey: #777777;

  /* Semantic */
  --color-success: #15803d;
  --color-warning: #b45309;
  --color-error: #b91c1c;
  --color-info: #1d4ed8;

  /* Application */
  --color-background: var(--color-warm-ivory);
  --color-surface: var(--color-white);
  --color-text-primary: var(--color-ink-black);
  --color-text-secondary: var(--color-muted-grey);
  --color-border: var(--color-ink-black);
  --color-primary: var(--color-electric-blue);
}
```

---

## 3. Typography

### 3.1 Typography direction

Tipografi menggunakan dua karakter utama:

- **Heading:** geometric sans-serif dengan bobot tebal.
- **Body:** neutral sans-serif yang nyaman dibaca.

Rekomendasi font:

- Heading: Space Grotesk.
- Body: Inter.

Fallback font:

- `Arial`
- `Helvetica`
- `sans-serif`

### 3.2 Font hierarchy

| Style      |  Ukuran |  Weight | Penggunaan             |
| ---------- | ------: | ------: | ---------------------- |
| Display    | 40–48px | 700–800 | Judul utama khusus     |
| H1         |    32px |     700 | Judul halaman          |
| H2         |    24px |     700 | Judul bagian           |
| H3         |    20px |     700 | Judul card             |
| H4         |    16px |     700 | Subjudul               |
| Body Large |    16px | 400–500 | Deskripsi penting      |
| Body       |    14px |     400 | Teks utama             |
| Small      |    12px | 400–500 | Metadata               |
| Label      | 12–14px |     600 | Label input dan status |

### 3.3 Typography rules

- Heading harus tegas dan memiliki hierarki yang jelas.
- Body text harus mudah dibaca.
- Gunakan line-height sekitar 1.5 untuk teks panjang.
- Gunakan line-height sekitar 1.2 untuk heading.
- Hindari penggunaan terlalu banyak variasi font weight.
- NIM, angka statistik, dan nilai similarity dapat menggunakan font dengan karakter tabular agar angka sejajar.

### 3.4 Suggested typography tokens

```css
:root {
  --font-heading: "Space Grotesk", Arial, sans-serif;
  --font-body: "Inter", Arial, sans-serif;

  --text-display: 3rem;
  --text-h1: 2rem;
  --text-h2: 1.5rem;
  --text-h3: 1.25rem;
  --text-h4: 1rem;
  --text-body-lg: 1rem;
  --text-body: 0.875rem;
  --text-small: 0.75rem;

  --line-height-heading: 1.2;
  --line-height-body: 1.5;
}
```

---

## 4. Spacing System

Gunakan sistem spacing berbasis kelipatan 4px agar konsisten.

| Token      | Value | Penggunaan            |
| ---------- | ----: | --------------------- |
| `space-1`  |   4px | Jarak sangat kecil    |
| `space-2`  |   8px | Jarak elemen kecil    |
| `space-3`  |  12px | Jarak label dan input |
| `space-4`  |  16px | Padding standar       |
| `space-5`  |  20px | Jarak antar elemen    |
| `space-6`  |  24px | Jarak antar komponen  |
| `space-8`  |  32px | Jarak antar bagian    |
| `space-10` |  40px | Jarak section         |
| `space-12` |  48px | Jarak section besar   |
| `space-16` |  64px | Jarak layout besar    |

### Spacing rules

- Card menggunakan padding 20–24px pada desktop.
- Form menggunakan jarak 16px antar field.
- Section utama menggunakan jarak 24–32px.
- Tabel menggunakan padding sel yang cukup agar mudah dibaca.
- Pada mobile, padding konten dapat dikurangi menjadi 16px.

### CSS tokens

```css
:root {
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;
}
```

---

## 5. Border, Radius, and Shadow

### 5.1 Border

Neo-brutalism menggunakan border tegas berwarna hitam.

| Token          | Value     | Penggunaan                    |
| -------------- | --------- | ----------------------------- |
| Border Thin    | 1px solid | Divider dan garis tabel       |
| Border Default | 2px solid | Card dan input                |
| Border Strong  | 3px solid | Card penting dan elemen utama |

Warna default border adalah Ink Black.

### 5.2 Radius

Bentuk komponen cenderung geometris dan tidak terlalu membulat.

| Token         |  Value | Penggunaan           |
| ------------- | -----: | -------------------- |
| Radius Small  |    4px | Input dan label      |
| Radius Medium |    6px | Button dan card      |
| Radius Large  |    8px | Modal dan panel      |
| Radius Full   | 9999px | Badge berbentuk pill |

Hindari radius yang terlalu besar pada card utama.

### 5.3 Hard shadow

Gunakan shadow hitam dengan offset tanpa blur.

| Token         | Value               | Penggunaan       |
| ------------- | ------------------- | ---------------- |
| Shadow Small  | `3px 3px 0 #111111` | Button dan input |
| Shadow Medium | `5px 5px 0 #111111` | Card standar     |
| Shadow Large  | `7px 7px 0 #111111` | Card unggulan    |

### CSS tokens

```css
:root {
  --border-thin: 1px solid var(--color-ink-black);
  --border-default: 2px solid var(--color-ink-black);
  --border-strong: 3px solid var(--color-ink-black);

  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-full: 9999px;

  --shadow-sm: 3px 3px 0 var(--color-ink-black);
  --shadow-md: 5px 5px 0 var(--color-ink-black);
  --shadow-lg: 7px 7px 0 var(--color-ink-black);
}
```

---

## 6. Geometric Decoration

Elemen geometris digunakan untuk memperkuat identitas visual SimComplexity.

### 6.1 Circle

- Warna utama: Electric Magenta.
- Digunakan sebagai dekorasi pada header, empty state, atau area identitas.
- Tidak boleh menutupi teks atau kontrol.

### 6.2 Triangle

- Warna utama: Electric Blue.
- Digunakan sebagai aksen pada section atau elemen dekoratif.
- Tidak boleh disalahartikan sebagai tombol atau ikon navigasi.

### 6.3 Green accents

- Warna utama: Neon Green.
- Digunakan pada highlight, garis aksen, atau bidang dekoratif kecil.
- Hindari penggunaan pada area teks panjang.

### 6.4 Decoration rules

- Dekorasi tidak boleh mengganggu informasi.
- Gunakan secukupnya.
- Jangan menambahkan bentuk geometris pada setiap komponen.
- Pertahankan keseimbangan antara area dekoratif dan area konten.

---

## 7. Component Specifications

## 7.1 Buttons

### Primary button

Penggunaan:

- Menjalankan analisis.
- Mengunggah notebook.
- Menyimpan dataset.
- Melakukan aksi utama.

Spesifikasi:

- Background: Electric Blue.
- Text: White.
- Border: 2px solid Ink Black.
- Shadow: Shadow Small.
- Font weight: 600–700.
- Radius: Radius Medium.

### Secondary button

Penggunaan:

- Reset filter.
- Kembali.
- Membuka detail.
- Aksi pendukung.

Spesifikasi:

- Background: White.
- Text: Ink Black.
- Border: 2px solid Ink Black.
- Shadow: Shadow Small.

### Accent button

Digunakan untuk aksi yang membutuhkan penekanan visual tambahan.

Pilihan:

- Neon Green dengan teks Ink Black.
- Electric Magenta dengan teks Ink Black.

### Button states

| State    | Perilaku                                       |
| -------- | ---------------------------------------------- |
| Default  | Border dan shadow terlihat                     |
| Hover    | Elemen bergeser sedikit ke arah shadow         |
| Active   | Shadow mengecil atau hilang                    |
| Focus    | Outline fokus terlihat                         |
| Disabled | Kontras dikurangi dan interaksi dinonaktifkan  |
| Loading  | Menampilkan spinner dan mencegah klik berulang |

Tombol harus memiliki label aksi yang jelas.

---

## 7.2 Cards

Card merupakan komponen utama untuk menampilkan statistik dan informasi.

Spesifikasi:

- Background: White.
- Border: 2px solid Ink Black.
- Shadow: Shadow Medium.
- Radius: Radius Medium.
- Padding: 20–24px.

Variasi card:

- Statistic Card.
- Dataset Card.
- Analysis History Card.
- Chart Card.
- Information Card.

Statistic Card:

- Label kecil.
- Angka utama berukuran besar.
- Keterangan tambahan jika diperlukan.
- Aksen warna secukupnya.

---

## 7.3 Tables

Tabel digunakan untuk data mahasiswa dan ranking similarity.

Spesifikasi:

- Background: White.
- Header menggunakan kontras yang jelas.
- Border dan divider berwarna Ink Black.
- Row height cukup untuk keterbacaan.
- Teks NIM tidak boleh terpotong tanpa mekanisme melihat detail.
- Nilai similarity menggunakan angka tabular.

Interaksi:

- Sorting.
- Search.
- Filtering.
- Pagination.
- Row selection.

Hover row dapat menggunakan latar netral atau aksen sangat ringan.

Pada mobile:

- Tampilkan kolom paling penting.
- Sediakan detail melalui pemilihan baris.
- Hindari mengecilkan font secara berlebihan.

---

## 7.4 Tabs

Tabs digunakan untuk:

- Memilih tipe A1/A2.
- Memilih pertanyaan Q1/Q2/Q3.

Spesifikasi:

- Border bawah atau border penuh yang tegas.
- Active tab menggunakan aksen warna.
- Label harus tetap terbaca.
- Perpindahan tab harus mempertahankan konteks analisis yang sedang dipilih.

Tab tidak boleh mengubah kelompok data secara tidak konsisten.

---

## 7.5 Inputs

Komponen input meliputi:

- Text input.
- Search input.
- Select.
- File input.
- Textarea.

Spesifikasi:

- Background: White.
- Border: 2px solid Ink Black.
- Radius: Radius Small.
- Padding: 10–12px.
- Font size minimal 14px.
- Label berada di atas input.

States:

- Default.
- Focus.
- Error.
- Disabled.
- Read-only.

Pesan validasi ditampilkan dekat dengan field terkait.

---

## 7.6 File Upload Area

Komponen upload digunakan untuk menerima beberapa file `.ipynb`.

Spesifikasi:

- Border 2–3px dashed Ink Black.
- Background White.
- Area cukup besar untuk drag and drop.
- Ikon upload sederhana.
- Instruksi format file yang didukung.
- Tombol untuk membuka file picker.

States:

- Empty.
- Drag over.
- Uploading.
- Uploaded.
- Invalid.
- Failed.

Daftar file yang diunggah ditampilkan di bawah area upload.

---

## 7.7 Badges and Status Labels

Badge digunakan untuk menunjukkan status atau tipe data.

Contoh:

- A1.
- A2.
- Completed.
- Processing.
- Pending.
- Failed.
- Valid.
- Invalid.

Ketentuan:

- Badge harus memiliki label teks.
- Jangan hanya mengandalkan warna.
- Status penting menggunakan warna semantic.
- Tipe A1/A2 dapat menggunakan aksen brand yang konsisten.

---

## 7.8 Alerts and Toasts

### Inline alert

Digunakan untuk informasi yang membutuhkan perhatian atau tindakan pengguna.

Variasi:

- Success.
- Warning.
- Error.
- Info.

Setiap alert dapat berisi:

- Ikon.
- Judul.
- Deskripsi.
- Aksi lanjutan jika diperlukan.

### Toast

Digunakan untuk informasi singkat setelah aksi berhasil atau perubahan status sederhana.

Toast tidak boleh menutupi kontrol penting.

---

## 7.9 Progress Bar

Digunakan untuk menampilkan perkembangan proses analisis.

Spesifikasi:

- Track berwarna netral.
- Progress menggunakan Electric Blue atau Neon Green.
- Border tegas.
- Persentase ditampilkan sebagai teks.
- Tahapan proses ditampilkan di dekat progress bar.

Progress bar tidak boleh memberikan kesan bahwa proses selesai jika backend belum melaporkan status completed.

---

## 7.10 Modal and Dialog

Digunakan untuk:

- Konfirmasi penghapusan.
- Konfirmasi tindakan penting.
- Detail informasi tambahan.

Spesifikasi:

- Background White.
- Border 2–3px Ink Black.
- Hard shadow.
- Radius Medium atau Large.
- Judul tegas.
- Tombol aksi utama dan sekunder.

Modal harus dapat ditutup dengan mekanisme yang jelas dan mendukung keyboard.

---

## 7.11 Empty State

Empty state digunakan ketika data belum tersedia atau hasil filter kosong.

Isi:

- Ilustrasi geometris sederhana.
- Judul.
- Penjelasan.
- Tombol aksi jika relevan.

Ilustrasi boleh menggunakan kombinasi lingkaran, segitiga, dan aksen neon.

---

## 8. Data Visualization Style

Grafik merupakan bagian penting SimComplexity karena aplikasi berfokus pada eksplorasi hasil penelitian.

### 8.1 Chart principles

- Data harus menjadi fokus utama.
- Warna tidak boleh mengganggu pembacaan.
- Label sumbu harus jelas.
- Legend digunakan jika terdapat beberapa seri.
- Gridline tipis dan netral.
- Hindari efek dekoratif yang tidak memberikan informasi.

### 8.2 Chart colors

Palet yang disarankan:

- Electric Blue untuk seri utama.
- Neon Green untuk seri pembanding.
- Electric Magenta untuk seri tambahan.
- Ink Black untuk teks dan garis penting.
- Muted Grey untuk gridline.

Tidak semua warna harus digunakan pada setiap grafik.

### 8.3 Chart typography

- Judul grafik: tebal dan jelas.
- Label sumbu: ukuran yang mudah dibaca.
- Tick label: konsisten.
- Nilai numerik: format desimal yang konsisten.

### 8.4 Similarity presentation

Nilai similarity harus selalu ditampilkan sebagai angka.

Progress bar boleh digunakan sebagai representasi visual tambahan, tetapi bukan pengganti nilai numerik.

Jangan memberikan warna kategori rendah, sedang, atau tinggi karena penelitian tidak menetapkan threshold klasifikasi similarity.

### 8.5 Matplotlib and Seaborn

Visualisasi yang dihasilkan backend menggunakan Matplotlib dan Seaborn harus mengikuti palet warna serta prinsip visual yang sama.

Hasil grafik disimpan sebagai PNG dan ditampilkan pada frontend.

---

## 9. Layout and Responsive Breakpoints

### 9.1 Breakpoints

Gunakan breakpoint berikut sebagai acuan:

| Device        | Width         |
| ------------- | ------------- |
| Mobile        | < 640px       |
| Tablet        | 640px–1023px  |
| Desktop       | 1024px–1279px |
| Large Desktop | >= 1280px     |

### 9.2 Layout rules

**Mobile**

- Satu kolom utama.
- Navigation drawer.
- Card disusun vertikal.
- Tabel menampilkan kolom penting.
- Detail perbandingan jawaban ditampilkan vertikal.

**Tablet**

- Layout fleksibel.
- Card dapat menggunakan dua kolom.
- Grafik dapat menggunakan satu atau dua kolom.
- Sidebar dapat diciutkan.

**Desktop**

- Sidebar di sisi kiri.
- Konten menggunakan grid.
- Dashboard memanfaatkan ruang horizontal.
- Perbandingan jawaban menggunakan dua kolom.

### 9.3 Content width

- Konten utama harus memiliki lebar maksimum yang sesuai.
- Tabel dapat memanfaatkan ruang horizontal.
- Halaman detail tidak harus menggunakan seluruh lebar layar.
- Padding konten disesuaikan dengan ukuran perangkat.

---

## 10. Motion and Interaction

Animasi digunakan secara sederhana untuk memberikan feedback interaksi.

### 10.1 Motion principles

- Durasi pendek.
- Transisi tidak berlebihan.
- Tidak menghambat interaksi.
- Mengutamakan feedback yang jelas.

### 10.2 Suggested transitions

| Interaction        | Duration |
| ------------------ | -------: |
| Button hover       |    120ms |
| Card hover         |    150ms |
| Sidebar transition |    200ms |
| Modal appearance   |    180ms |
| Toast appearance   |    180ms |

### 10.3 Reduced motion

Aplikasi harus menghormati preferensi `prefers-reduced-motion` pada sistem pengguna.

---

## 11. Accessibility

Ketentuan:

- Kontras teks dan background harus memadai.
- Semua input memiliki label.
- Tombol memiliki nama aksi yang jelas.
- Semua interaksi penting dapat dilakukan dengan keyboard.
- Focus indicator harus terlihat.
- Status tidak hanya dibedakan melalui warna.
- Grafik memiliki judul dan label.
- Tabel menggunakan struktur header yang jelas.
- Ukuran teks tidak terlalu kecil.
- Dekorasi tidak boleh mengganggu screen reader atau navigasi.

---

## 12. Tailwind CSS and Custom CSS Guidelines

Implementasi menggunakan Tailwind CSS dan custom CSS.

### 12.1 Tailwind usage

Tailwind digunakan untuk:

- Layout.
- Flexbox dan grid.
- Spacing.
- Responsive utilities.
- Typography utilities.
- State utilities.

### 12.2 Custom CSS usage

Custom CSS digunakan untuk:

- Design tokens.
- Hard shadow.
- Efek neo-brutalism.
- Geometric decoration.
- Komponen khusus.
- Styling grafik dan elemen visual yang tidak praktis dibuat dengan utility classes.

### 12.3 Component consistency

Komponen yang digunakan berulang harus dibuat sebagai reusable React components.

Contoh:

- Button.
- Card.
- StatisticCard.
- DataTable.
- Badge.
- Tabs.
- Input.
- Alert.
- Modal.
- ProgressBar.
- EmptyState.
- FileUpload.

### 12.4 Avoid duplication

- Jangan mendefinisikan warna yang sama dengan nilai berbeda di banyak file.
- Jangan membuat variasi komponen tanpa kebutuhan.
- Gunakan design tokens sebagai sumber nilai visual.
- Perubahan design token harus tercermin secara konsisten di seluruh aplikasi.

---

## 13. Suggested Design Token File

Contoh struktur file CSS global:

```css
:root {
  /* Brand colors */
  --color-neon-green: #01ff06;
  --color-electric-magenta: #fe02fc;
  --color-electric-blue: #0001fb;

  /* Neutral colors */
  --color-warm-ivory: #f5f0e8;
  --color-white: #ffffff;
  --color-ink-black: #111111;
  --color-muted-grey: #777777;

  /* Semantic colors */
  --color-success: #15803d;
  --color-warning: #b45309;
  --color-error: #b91c1c;
  --color-info: #1d4ed8;

  /* Typography */
  --font-heading: "Space Grotesk", Arial, sans-serif;
  --font-body: "Inter", Arial, sans-serif;

  /* Spacing */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;

  /* Border */
  --border-default: 2px solid var(--color-ink-black);
  --border-strong: 3px solid var(--color-ink-black);

  /* Radius */
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-full: 9999px;

  /* Shadow */
  --shadow-sm: 3px 3px 0 var(--color-ink-black);
  --shadow-md: 5px 5px 0 var(--color-ink-black);
  --shadow-lg: 7px 7px 0 var(--color-ink-black);

  /* Layout */
  --sidebar-width: 260px;
  --sidebar-collapsed-width: 76px;
  --content-max-width: 1600px;
}
```

---

## 14. Design System Acceptance Criteria

Design system dianggap siap digunakan apabila:

1. Semua warna utama dan netral memiliki token yang konsisten.
2. Tipografi memiliki hierarki yang jelas.
3. Spacing menggunakan skala yang konsisten.
4. Card, button, input, tabel, dan komponen utama memiliki spesifikasi.
5. Border dan shadow mengikuti gaya neo-brutalism.
6. Penggunaan neon tetap seimbang dan tidak mengurangi keterbacaan.
7. Grafik menggunakan palet warna yang konsisten.
8. Komponen memiliki state default, hover, focus, disabled, dan loading jika relevan.
9. Layout mendukung desktop, tablet, dan mobile.
10. Interaksi mendukung keyboard dan focus indicator.
11. Komponen yang berulang menggunakan reusable React components.
12. Design tokens menjadi sumber utama nilai visual aplikasi.

---

## 15. Related Documents

- `PRD.md` — Product requirements.
- `DESIGN.md` — Struktur halaman, layout, dan interaksi UI/UX.
- `Architecture.md` — Arsitektur teknis aplikasi.
- `Database.md` — Struktur database dan relasi data.
- `UML.md` — Diagram dan alur sistem.

Design System ini menjadi acuan implementasi visual SimComplexity agar seluruh halaman dan komponen memiliki identitas yang konsisten.
