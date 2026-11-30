import { PageHeader } from "../components/PageHeader";

export function AboutPage() {
  return (
    <section className="page">
      <PageHeader
        title="Tentang Penelitian"
        description="Konteks metode, dataset, dan batasan interpretasi hasil similarity."
      />
      <div className="placeholder-card">
        <p>
          Analisis menggunakan TF-IDF dan cosine similarity pada jawaban
          notebook mahasiswa.
        </p>
        <p className="muted">
          Nilai similarity adalah kemiripan teks deskriptif, bukan bukti
          plagiarisme, bukan penilaian pemahaman, dan bukan penilaian
          kebenaran jawaban.
        </p>
      </div>
    </section>
  );
}
