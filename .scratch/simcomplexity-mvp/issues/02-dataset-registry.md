# 02: Registry dataset dan halaman Data Mahasiswa

**What to build:** Dosen dapat membuat, melihat daftar/detail, memilih, dan menghapus dataset. Halaman Data Mahasiswa menampilkan dataset terpilih dan ringkasannya; daftar mahasiswa masih kosong sampai upload.

**Blocked by:** 01.

**Status:** ready-for-agent

**Sumber:** `TASK.md §2`, `§5`, `§6`; `PRD §6.1` (Manajemen Dataset); `Architecture §11.2`; `Database §4.1`; `DESIGN §4.2`.

- [ ] Tabel `datasets` dengan UUID, nama, deskripsi, `file_count`, `student_count`, dan timestamp; dibuat lewat migrasi.
- [ ] Endpoint `GET/POST /datasets`, `GET/DELETE /datasets/{dataset_id}` berfungsi.
- [ ] Halaman Data Mahasiswa menampilkan daftar dataset, pemilih dataset, ringkasan, empty/loading/error state, dan konfirmasi hapus.
- [ ] Hapus dataset menghapus record dan relasi mahasiswa, tetapi tidak menghapus riwayat analisis.
- [ ] Test CRUD dan aturan hapus dataset lulus.
