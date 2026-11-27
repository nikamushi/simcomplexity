# 13: Verifikasi end-to-end dan kesiapan MVP

**What to build:** Aplikasi lokal memenuhi seluruh kriteria MVP dan tidak mengubah artefak penelitian.

**Blocked by:** 12 (semua tiket sebelumnya).

**Status:** ready-for-agent

**Sumber:** `TASK.md §8`; `PRD §20`; `DESIGN §10`; `DesignSystem §14`; `Database §19`; `UML §9`.

- [ ] Alur dataset awal berjalan sampai 63 mahasiswa, 189 dokumen, enam kelompok, dan 2.901 pasangan.
- [ ] Notebook invalid, duplikat, dan jawaban kosong tidak menghentikan batch; masalah tampil jelas.
- [ ] Konfigurasi TF-IDF dan hasilnya konsisten dengan `notebooks/04_tfidf.ipynb`.
- [ ] Penghapusan dataset/analisis, backup/restore, status error, dan state UI diuji.
- [ ] Semua 18 kriteria penerimaan `PRD §20` terpenuhi.
- [ ] Diff Git hanya menyentuh `app/`, konfigurasi baru, `.scratch/`, dan dokumentasi yang disetujui; notebook/dataset/`hasil_*` tidak berubah.
