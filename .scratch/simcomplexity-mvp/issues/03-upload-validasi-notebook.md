# 03: Upload dan validasi notebook

**What to build:** Dosen mengunggah banyak file `.ipynb`; sistem memvalidasi, mengekstrak NIM/tipe/jawaban, menyimpan mahasiswa dan kelengkapan, lalu menampilkan ringkasan serta daftar masalah sebelum analisis.

**Blocked by:** 02.

**Status:** ready-for-agent

**Sumber:** `TASK.md §3`; `PRD §8`, `§11.2`; `Architecture §6`, `§13`; `UML §3.2`.

- [ ] Upload multipart menerima banyak `.ipynb`, ekstensi case-insensitive, dibaca dengan `nbformat`, dan tidak mengeksekusi kode notebook.
- [ ] NIM diambil dari isi notebook, fallback ke nama file, lalu dicatat sebagai masalah jika tetap tidak ditemukan.
- [ ] Tipe A1/A2 dan jawaban marker `(1A)`, `(2A)`, `(3A)` diekstrak; cell kode visualisasi graf diabaikan.
- [ ] Duplikat NIM+tipe mempertahankan notebook valid pertama; jawaban kosong hanya melewati soal terkait; notebook rusak dilewati tanpa menghentikan batch.
- [ ] `students` dan `dataset_students` tersimpan dengan constraint unik `(dataset_id, nim, tipe)`, flag Q1/Q2/Q3, dan `source_filename`.
- [ ] UI menampilkan jumlah file, mahasiswa, distribusi A1/A2, kelengkapan Q1/Q2/Q3, duplikat, file bermasalah, dan daftar masalah.
- [ ] File upload di `temp/` dibersihkan setelah selesai atau dibatalkan.
