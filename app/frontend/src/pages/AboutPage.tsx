import { PageHeader } from "../components/PageHeader";

export function AboutPage() {
  return (
    <section className="page about-page">
      <PageHeader
        title="Tentang Penelitian"
        description="Konteks metode, data, dan batasan interpretasi hasil similarity."
      />

      <article className="panel">
        <h2>Gambaran penelitian</h2>
        <p>
          SimComplexity mengeksplorasi kemiripan jawaban mahasiswa pada tugas
          algoritma A1 (Brute Force) dan A2 (Greedy). Aplikasi membantu dosen
          membandingkan pola teks tanpa menilai kebenaran jawaban.
        </p>
      </article>

      <article className="panel">
        <h2>Tujuan metode</h2>
        <p>
          TF-IDF mengubah teks menjadi representasi vektor berdasarkan bobot
          istilah. Cosine similarity mengukur sudut antarvektor sebagai skor
          kemiripan numerik.
        </p>
      </article>

      <article className="panel">
        <h2>Konfigurasi TF-IDF</h2>
        <ul className="dialog__list">
          <li>Token khusus mempertahankan notasi seperti <code>o(n)</code>, angka, dan nama rute.</li>
          <li>N-gram 1–2, <code>lowercase=False</code>, IDF smooth, norma L2, dan <code>min_df=1</code>.</li>
          <li>Teks tidak diberi preprocessing tambahan di luar konfigurasi pipeline penelitian.</li>
        </ul>
      </article>

      <article className="panel">
        <h2>Kelompok penelitian</h2>
        <div className="validation-grid">
          <p><strong>A1</strong> — Brute Force</p>
          <p><strong>A2</strong> — Greedy</p>
          <p><strong>Q1</strong> — Pertanyaan teori</p>
          <p><strong>Q2</strong> — Implementasi</p>
          <p><strong>Q3</strong> — Kompleksitas</p>
        </div>
        <p className="muted">Hanya enam kelompok yang dibuat: A1_Q1 sampai A2_Q3.</p>
      </article>

      <article className="panel panel--warning">
        <h2>Batasan interpretasi</h2>
        <ul className="dialog__list">
          <li>Similarity bukan ukuran kebenaran jawaban atau pemahaman mahasiswa.</li>
          <li>Similarity bukan bukti plagiarisme atau kesamaan sumber.</li>
          <li>TF-IDF berbasis kata/n-gram, bukan pemahaman semantik penuh.</li>
          <li>Perbedaan istilah atau urutan rute dapat mengubah skor.</li>
          <li>Nilai deskriptif harus dibaca bersama teks jawaban asli.</li>
        </ul>
      </article>
    </section>
  );
}
