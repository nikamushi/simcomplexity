# 01: Walking skeleton aplikasi lokal

**What to build:** Aplikasi React + Vite dan FastAPI yang bisa dijalankan lokal, terhubung ke SQLite, dan menampilkan hasil panggilan `/api/health` di shell UI. Shell menyediakan navigasi lima halaman dengan placeholder.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

**Sumber:** `TASK.md §1`; `Architecture §1.1`, `§3`; `PRD §13.5`, `§13.7`, `§15`.

- [ ] Struktur `app/frontend`, `app/backend`, dan `app/storage` mengikuti pemisahan modul `Architecture §3`.
- [ ] Frontend dan backend berjalan lokal; backend default bind `127.0.0.1`; Vite mem-proxy `/api`.
- [ ] `/api/health` mengembalikan status 200; UI menampilkan hasilnya.
- [ ] SQLite terbuka dengan foreign key aktif; Alembic terpasang dan siap membuat migrasi.
- [ ] `.env.example` dan aturan ignore untuk database, hasil analisis, file temporer, dan backup tersedia.
- [ ] Notebook, dataset mentah, dan `notebooks/hasil_*` tidak berubah.
