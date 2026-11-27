# 10: Riwayat dan penghapusan data

**What to build:** Dosen dapat membuka kembali riwayat analisis, menghapus dataset tanpa kehilangan riwayat, dan menghapus analisis beserta folder hasilnya.

**Blocked by:** 08, 02.

**Status:** ready-for-agent

**Sumber:** `TASK.md §2`, `§6`; `PRD §17`; `Database §5`, `§13`; `DESIGN §4.1` (recent history), `§4.2` (dataset deletion).

- [ ] Daftar riwayat analisis menampilkan status, dataset snapshot, waktu, dan tautan detail.
- [ ] Riwayat dapat dibuka kembali setelah dataset sumber dihapus.
- [ ] Hapus dataset menghapus record/relasi tetapi mempertahankan snapshot, riwayat, dan folder hasil.
- [ ] Hapus analisis menghapus record dan folder `storage/analyses/{analysis_id}/`.
- [ ] Konfirmasi penghapusan dan pesan hasil tersedia di UI.
- [ ] Test aturan hapus dataset/analisis lulus.
