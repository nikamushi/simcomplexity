# 11: Backup dan restore

**What to build:** Dosen dapat membuat backup ZIP database dan storage, melihat daftar backup, mengunduhnya, dan memulihkan arsip tervalidasi.

**Blocked by:** 10.

**Status:** ready-for-agent

**Sumber:** `TASK.md §7`; `PRD §18`; `Architecture §15`; `Database §14`.

- [ ] Backup ZIP berisi database SQLite, direktori storage, metadata backup, dan versi aplikasi.
- [ ] Endpoint membuat, mendaftar, mengunduh, dan restore backup berfungsi.
- [ ] Restore menolak arsip dengan path traversal dan menolak saat ada analisis aktif.
- [ ] Restore memulihkan database dan storage secara konsisten; arsip invalid tidak merusak data existing.
- [ ] UI menyediakan kontrol backup, daftar, unduh, dan restore dengan konfirmasi.
- [ ] Test backup/restore dan validasi arsip lulus.
