# Design System — SimComplexity

## 1. Overview

Design System SimComplexity menjadi pedoman visual dan komponen antarmuka untuk seluruh halaman aplikasi.

Identitas visual menggunakan **Neon Psychedelic Neo-Brutalism**, dengan karakteristik warna neon, border tebal, hard shadow, tipografi bold, dan elemen geometris.

Prinsip utama sistem warna:

- Neon Green sebagai background utama.
- Electric Magenta sebagai primary.
- Electric Blue sebagai secondary.
- Warna lainnya berfungsi sebagai support.

---

## 2. Color Tokens

### 2.1 Brand Colors

| Token              | Nama             | HEX       | Fungsi                           |
| ------------------ | ---------------- | --------- | -------------------------------- |
| `color-background` | Neon Green       | `#01FF06` | Background utama aplikasi        |
| `color-primary`    | Electric Magenta | `#FE02FC` | Aksi utama dan highlight         |
| `color-secondary`  | Electric Blue    | `#0001FB` | Aksi sekunder dan elemen pembeda |

### 2.2 Support Colors

| Token                 | Nama       | HEX       | Fungsi                           |
| --------------------- | ---------- | --------- | -------------------------------- |
| `color-surface`       | White      | `#FFFFFF` | Kartu dan panel utama            |
| `color-surface-muted` | Warm Ivory | `#F5F0E8` | Panel alternatif dan area konten |
| `color-text`          | Ink Black  | `#111111` | Teks utama                       |
| `color-muted`         | Muted Grey | `#777777` | Teks pendukung                   |
| `color-border`        | Ink Black  | `#111111` | Border komponen                  |
| `color-shadow`        | Ink Black  | `#111111` | Hard shadow                      |

### 2.3 Semantic Colors

Warna semantic merupakan warna support untuk menyampaikan status sistem, bukan menggantikan warna brand.

| Token           | Fungsi          |
| --------------- | --------------- |
| `color-success` | Proses berhasil |
| `color-warning` | Peringatan      |
| `color-error`   | Kesalahan       |
| `color-info`    | Informasi       |

Nilai semantic dapat menggunakan variasi warna yang kontras dan tetap konsisten dengan tema. Jangan mengubah peran Neon Green, Magenta, dan Blue sebagai warna brand utama.

### 2.4 Color Usage Rules

1. Neon Green digunakan sebagai latar utama halaman aplikasi.
2. Electric Magenta digunakan untuk tombol primary, highlight, progress utama, dan elemen interaktif terpenting.
3. Electric Blue digunakan untuk tombol secondary, navigasi alternatif, dan informasi pembeda.
4. White digunakan untuk kartu, tabel, modal, dan panel utama.
5. Warm Ivory digunakan untuk panel alternatif atau area konten yang membutuhkan variasi.
6. Ink Black digunakan untuk teks utama, border, dan bayangan.
7. Muted Grey digunakan untuk teks sekunder dan informasi pendukung.
8. Hindari penggunaan ketiga warna neon secara bersamaan dalam satu komponen jika menyebabkan gangguan keterbacaan.

---

## 3. Typography

### 3.1 Font Direction

Gunakan jenis huruf sans-serif modern dengan karakter tegas.

Rekomendasi:

- Heading: Space Grotesk atau sans-serif bold sejenis.
- Body: Inter atau sans-serif sejenis.
- Monospace: JetBrains Mono atau monospace sejenis.

### 3.2 Typography Scale

| Token       | Ukuran | Weight  | Penggunaan      |
| ----------- | -----: | ------- | --------------- |
| `text-xs`   |   12px | 400–500 | Label tambahan  |
| `text-sm`   |   14px | 400–500 | Teks sekunder   |
| `text-base` |   16px | 400     | Teks isi        |
| `text-lg`   |   18px | 500–600 | Subheading      |
| `text-xl`   |   20px | 600     | Judul kartu     |
| `text-2xl`  |   24px | 700     | Heading halaman |
| `text-3xl`  |   30px | 700     | Angka statistik |
| `text-4xl`  |   36px | 700–800 | Heading utama   |

### 3.3 Typography Rules

- Heading menggunakan weight tebal.
- Body menggunakan weight normal.
- NIM, angka statistik, dan nilai similarity dapat menggunakan tabular numbers.
- Hindari penggunaan terlalu banyak variasi font.
- Pastikan ukuran teks tabel tetap nyaman dibaca.

---

## 4. Spacing and Layout

Gunakan basis spacing 4px.

| Token      | Ukuran |
| ---------- | -----: |
| `space-1`  |    4px |
| `space-2`  |    8px |
| `space-3`  |   12px |
| `space-4`  |   16px |
| `space-5`  |   20px |
| `space-6`  |   24px |
| `space-8`  |   32px |
| `space-10` |   40px |
| `space-12` |   48px |
| `space-16` |   64px |

### 4.1 Layout Rules

- Sidebar desktop memiliki lebar sekitar 240–260px.
- Main content menggunakan sisa ruang yang tersedia.
- Konten utama memiliki padding 24–32px pada desktop.
- Jarak antarkartu sekitar 16–24px.
- Mobile menggunakan padding 16px.
- Gunakan grid yang fleksibel untuk kartu statistik dan grafik.

### 4.2 Responsive Breakpoints

| Breakpoint   | Ukuran     | Perilaku                                |
| ------------ | ---------- | --------------------------------------- |
| Mobile       | < 640px    | Satu kolom, sidebar drawer              |
| Tablet       | 640–1023px | Grid fleksibel, sidebar collapsible     |
| Desktop      | ≥ 1024px   | Sidebar dan layout multi-kolom          |
| Wide Desktop | ≥ 1280px   | Konten lebih luas dengan batas maksimal |

---

## 5. Border, Radius, and Shadow

### 5.1 Border

| Token            | Nilai |
| ---------------- | ----- |
| `border-thin`    | 1px   |
| `border-default` | 2px   |
| `border-strong`  | 3px   |

Border utama menggunakan Ink Black.

### 5.2 Radius

| Token         | Nilai  |
| ------------- | ------ |
| `radius-sm`   | 4px    |
| `radius-md`   | 8px    |
| `radius-lg`   | 12px   |
| `radius-xl`   | 16px   |
| `radius-full` | 9999px |

Gunakan sudut sedikit membulat agar tetap sesuai dengan gaya Neo-Brutalism.

### 5.3 Shadow

Gunakan hard offset shadow tanpa blur.

| Token       | Nilai                 |
| ----------- | --------------------- |
| `shadow-sm` | 3px 3px 0px `#111111` |
| `shadow-md` | 5px 5px 0px `#111111` |
| `shadow-lg` | 7px 7px 0px `#111111` |

---

## 6. Component Specifications

### 6.1 Button

**Primary Button**

- Background: Electric Magenta.
- Text: Ink Black.
- Border: 2px solid Ink Black.
- Shadow: `shadow-sm`.
- Hover: sedikit bergeser atau shadow berubah.
- Active: efek pressed.

**Secondary Button**

- Background: Electric Blue.
- Text: White.
- Border: 2px solid Ink Black.
- Shadow: `shadow-sm`.

**Tertiary Button**

- Background: White atau Warm Ivory.
- Text: Ink Black.
- Border: 2px solid Ink Black.

**Disabled Button**

- Background: Muted Grey atau variasi netral.
- Tidak menampilkan efek hover.
- Tetap memiliki kontras yang cukup.

### 6.2 Card

- Background: White atau Warm Ivory.
- Border: 2px solid Ink Black.
- Shadow: `shadow-md`.
- Radius: `radius-md`.
- Padding: 16–24px.

Kartu digunakan untuk statistik, grafik, informasi dataset, dan panel detail.

### 6.3 Table

- Background: White.
- Header: Warm Ivory atau Ink Black dengan teks kontras.
- Border: Ink Black.
- Row hover: variasi surface yang lembut.
- Selected row: highlight Electric Magenta dengan teks Ink Black.
- Nilai similarity menggunakan angka dan progress bar.

Pada layar mobile, tabel dapat menampilkan kolom terpenting dan membuka detail melalui pemilihan baris.

### 6.4 Tabs

- Tab aktif: Electric Magenta dengan teks Ink Black.
- Tab tidak aktif: White atau Warm Ivory.
- Tab sekunder dapat menggunakan Electric Blue.
- Border: Ink Black.
- Radius: `radius-sm` atau `radius-md`.

### 6.5 Input

- Background: White.
- Text: Ink Black.
- Border: 2px solid Ink Black.
- Focus: outline Electric Magenta.
- Placeholder: Muted Grey.

### 6.6 Alert and Toast

| Jenis   | Penggunaan                         |
| ------- | ---------------------------------- |
| Success | Proses berhasil                    |
| Warning | Peringatan atau data tidak lengkap |
| Error   | Kesalahan pemrosesan               |
| Info    | Informasi tambahan                 |

Alert menggunakan background support, border hitam, dan aksen semantic sesuai jenis pesan.

### 6.7 Progress

- Track: Warm Ivory atau variasi netral.
- Progress utama: Electric Magenta.
- Informasi tahap sekunder: Electric Blue.
- Label persentase: Ink Black.

### 6.8 Empty State

- Background: White atau Warm Ivory.
- Border: 2px solid Ink Black.
- Ilustrasi menggunakan bentuk geometris.
- Aksen visual menggunakan Magenta dan Blue.
- Sertakan penjelasan singkat dan tombol tindakan primary.

---

## 7. Data Visualization Tokens

Visualisasi harus konsisten dengan identitas brand tanpa mengurangi keterbacaan.

| Token             | Warna     | Penggunaan           |
| ----------------- | --------- | -------------------- |
| `chart-primary`   | `#FE02FC` | Seri data utama      |
| `chart-secondary` | `#0001FB` | Seri data pembanding |
| `chart-text`      | `#111111` | Label dan sumbu      |
| `chart-grid`      | `#777777` | Garis bantu          |
| `chart-surface`   | `#FFFFFF` | Background grafik    |

Aturan:

- Gunakan Magenta dan Blue untuk membedakan seri data.
- Gunakan Ink Black untuk judul, label, dan angka.
- Hindari background Neon Green pada area plot jika mengurangi keterbacaan.
- Jangan menggunakan warna untuk mengklasifikasikan similarity sebagai bukti plagiarisme.
- Sediakan legenda untuk setiap grafik dengan lebih dari satu seri.

---

## 8. Interaction and Motion

### 8.1 Hover

- Tombol memberikan perubahan visual yang jelas.
- Kartu dapat menggunakan efek pergeseran kecil.
- Baris tabel menampilkan highlight saat diarahkan.

### 8.2 Active

- Tombol memberikan efek pressed.
- Tab aktif menggunakan warna primary.
- Item navigasi aktif ditandai dengan warna primary.

### 8.3 Transition

- Gunakan transisi sekitar 150–200ms.
- Hindari animasi berlebihan.
- Animasi progress digunakan untuk memberikan feedback proses analisis.
- Hormati preferensi `prefers-reduced-motion`.

---

## 9. Accessibility

1. Gunakan Ink Black untuk teks di atas Neon Green, Magenta, White, dan Warm Ivory.
2. Gunakan White untuk teks di atas Electric Blue.
3. Jangan menggunakan teks kecil berwarna Magenta atau Blue di atas Neon Green.
4. Pastikan kontras teks dan background dapat dibaca.
5. Jangan mengandalkan warna saja untuk menunjukkan status.
6. Sediakan label untuk input dan tombol.
7. Pastikan navigasi keyboard dapat digunakan.
8. Tampilkan focus indicator yang jelas.
9. Sediakan alternatif teks untuk informasi visual penting.

---

## 10. Design Token Reference

Contoh token CSS yang dapat digunakan dalam implementasi:

```css
:root {
  /* Brand Colors */
  --color-background: #01ff06;
  --color-primary: #fe02fc;
  --color-secondary: #0001fb;

  /* Support Colors */
  --color-surface: #ffffff;
  --color-surface-muted: #f5f0e8;
  --color-text: #111111;
  --color-muted: #777777;
  --color-border: #111111;
  --color-shadow: #111111;

  /* Typography */
  --font-heading: "Space Grotesk", sans-serif;
  --font-body: "Inter", sans-serif;
  --font-mono: "JetBrains Mono", monospace;

  /* Border */
  --border-default: 2px;
  --border-strong: 3px;

  /* Radius */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;

  /* Shadow */
  --shadow-sm: 3px 3px 0 var(--color-shadow);
  --shadow-md: 5px 5px 0 var(--color-shadow);
  --shadow-lg: 7px 7px 0 var(--color-shadow);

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
}
```

---

## 11. Implementation Guidelines

- Gunakan CSS variables atau design tokens untuk seluruh warna.
- Hindari menulis kode HEX secara berulang pada setiap komponen.
- Gunakan komponen yang konsisten untuk button, card, table, tabs, input, dan alert.
- Pastikan semua halaman menggunakan hierarki warna yang sama.
- Gunakan surface support untuk area yang memuat banyak teks atau data.
- Uji tampilan pada desktop, tablet, dan mobile.
- Periksa keterbacaan warna sebelum menyelesaikan implementasi.

---

## 12. Design System Summary

Identitas visual SimComplexity ditentukan oleh tiga warna utama:

- **Neon Green:** background utama.
- **Electric Magenta:** primary.
- **Electric Blue:** secondary.

Warna support digunakan untuk menjaga keterbacaan, kontras, dan keseimbangan visual.

Seluruh komponen harus mengikuti hierarki tersebut agar tampilan aplikasi konsisten, mudah dikenali, dan tetap nyaman digunakan untuk mengeksplorasi data penelitian.
