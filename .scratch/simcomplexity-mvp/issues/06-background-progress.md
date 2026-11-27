# 06: Eksekusi background dan progress analisis

**What to build:** Dosen menjalankan analisis dari halaman Analisis Similarity, melihat progress persentase dan tahap, lalu menerima status selesai atau gagal. Analisis berjalan di BackgroundTasks dan status stale ditandai saat restart.

**Blocked by:** 05.

**Status:** ready-for-agent

**Sumber:** `TASK.md §5`, `§6`; `PRD §11.2`, `§19`; `Architecture §8`; `DESIGN §4.3`; `UML §4.1`.

- [ ] `POST /analyses/validate` dan `POST /analyses` menerima multipart serta memisahkan validasi dari eksekusi.
- [ ] Status bergerak `pending` → `processing` → `completed`/`failed`; `progress` 0–100 dan `current_stage` tersimpan.
- [ ] Saat aplikasi dimulai ulang, record `pending`/`processing` yang tertinggal ditandai `failed`/interrupted dan dapat dijalankan ulang.
- [ ] Halaman Analisis Similarity menampilkan tombol jalankan, progress, tahap, completion, dan error.
- [ ] Polling status berhenti saat selesai/gagal; tidak ada request berulang tanpa batas.
- [ ] Test lifecycle dan restart lulus.
