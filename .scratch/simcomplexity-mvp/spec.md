# SimComplexity MVP — Spec

**Spec utama:** `TASK.md` di root. **Sumber kebenaran:** `docs/PRD.md`, `docs/Architecture.md`, `docs/Database.md`, `docs/DESIGN.md`, `docs/DesignSystem.md`, `docs/UML.md`.

**Problem:** Dosen perlu mengeksplorasi hasil penelitian similarity jawaban notebook secara lokal tanpa mengubah artefak penelitian.

**Solution:** Aplikasi React + Vite dan FastAPI + SQLModel + SQLite yang mengelola dataset, memvalidasi notebook, menjalankan pipeline TF-IDF dan cosine similarity sesuai penelitian, lalu menyajikan hasil, ekspor, riwayat, dan backup.

**Scope:** 18 fitur MVP pada `PRD §6.1`.

**Out of scope:** Login/role, cloud, database eksternal, penilaian benar/salah, deteksi plagiarisme definitif, threshold kategori, penyimpanan permanen notebook, dan analisis semantik penuh (`PRD §6.2`).

**Acceptance:** `PRD §20`, `DESIGN §10`, `DesignSystem §14`, `Database §19`.

**Interpretasi:** Similarity adalah kemiripan teks deskriptif, bukan bukti plagiarisme atau penilaian kebenaran.

**Tickets:** `issues/`.
