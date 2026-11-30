import { PageHeader } from "../components/PageHeader";

export function ComparisonPage() {
  return (
    <section className="page">
      <PageHeader
        title="Perbandingan Jawaban"
        description="Bandingkan dua jawaban asli berdampingan dan telusuri ranking pasangan per kelompok."
      />
      <div className="placeholder-card">
        <p>Belum ada pasangan jawaban.</p>
        <p className="muted">
          Hasil perbandingan muncul setelah analisis selesai.
        </p>
      </div>
    </section>
  );
}
