# 05: Engine analisis dan artefak hasil

**What to build:** Analisis dapat dijalankan dari dataset tervalidasi dan menghasilkan enam kelompok, pasangan unik, statistik, ranking, serta artefak hasil di storage. Verifikasi lewat API dan test; progress UI menyusul di tiket 06.

**Blocked by:** 04.

**Status:** ready-for-agent

**Sumber:** `TASK.md §2`, `§4`; `PRD §9`; `Architecture §7`, `§9`; `Database §7`, `§12`; `notebooks/04_tfidf.ipynb`.

- [ ] Tokenizer dan konfigurasi TF-IDF identik dengan pipeline penelitian; tidak ada preprocessing tambahan.
- [ ] Pengelompokan hanya `A1_Q1` sampai `A2_Q3`; tidak ada perbandingan lintas algoritma atau lintas soal.
- [ ] Cosine similarity menghitung pasangan unik tanpa self-pair, diurutkan descending, nilai asli disimpan, tanpa threshold kategori.
- [ ] Statistik minimum, maksimum, rata-rata, median, dan standar deviasi dihitung per kelompok; ranking pasangan tersedia.
- [ ] Artefak `metadata.json`, `summary.csv`, `pair_results/*.csv`, dan `answers/*.json` ditulis dengan path relatif terhadap storage.
- [ ] Endpoint membuat analisis dan membaca summary/pairs/pair detail/answers berfungsi.
- [ ] Fixture dataset awal menghasilkan 189 dokumen, enam kelompok, dan 2.901 pasangan unik.
