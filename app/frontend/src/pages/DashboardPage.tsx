import { PageHeader } from "../components/PageHeader";

export function DashboardPage() {
  return (
    <section className="page">
      <PageHeader
        title="Dashboard"
        description="Ringkasan dataset, statistik similarity, grafik, pasangan tertinggi, dan riwayat analisis terbaru."
      />
      <div className="placeholder-card">
        <p>Belum ada analisis.</p>
        <p className="muted">
          Unggah notebook pada halaman Analisis Similarity untuk mulai
          mengeksplorasi hasil.
        </p>
      </div>
    </section>
  );
}
