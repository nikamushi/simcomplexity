# 09: Perbandingan jawaban

**What to build:** Dosen memilih analisis dan kelompok, melihat ranking pasangan, memfilter/mengurutkan, lalu membandingkan dua jawaban asli berdampingan.

**Blocked by:** 06.

**Status:** ready-for-agent

**Sumber:** `TASK.md §6`; `PRD §14.4`; `DESIGN §4.4`; `Architecture §11.5`; `UML §4.2`.

- [ ] Halaman menyediakan pemilih analisis, tab A1/A2, dan tab Q1/Q2/Q3.
- [ ] Hanya kombinasi kelompok yang valid yang dapat dipilih; `group_id` dibatasi enam kelompok.
- [ ] Tabel ranking menampilkan NIM, similarity, dan dapat diurutkan/difilter/dicari.
- [ ] Detail pasangan menampilkan dua jawaban asli berdampingan.
- [ ] Empty, loading, dan error state tersedia.
- [ ] Test pemilihan kelompok dan detail pasangan lulus.
