# 07: Visualisasi dan ekspor hasil

**What to build:** Dosen dapat melihat grafik PNG hasil analisis dan mengunduh CSV/PNG dari hasil yang sama dengan tampilan.

**Blocked by:** 06.

**Status:** ready-for-agent

**Sumber:** `TASK.md §7`; `Architecture §14`; `PRD §6.1` (Ekspor, Visualisasi); `DESIGN §9.4`; `DesignSystem §8`.

- [ ] Grafik PNG dibuat di backend dengan Matplotlib/Seaborn dan disimpan di direktori analisis.
- [ ] Endpoint daftar grafik, grafik per nama, dan ekspor CSV/PNG berfungsi.
- [ ] CSV mencakup summary, seluruh pasangan, ranking, dan jawaban asli dengan identitas kelompok/NIM/similarity.
- [ ] Frontend menampilkan grafik, memperbesar, dan menyediakan tombol unduh.
- [ ] Ekspor memakai hasil analisis yang sama; tidak menghitung ulang similarity.
- [ ] Test isi CSV dan ketersediaan PNG lulus.
