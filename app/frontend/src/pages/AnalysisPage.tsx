import { PageHeader } from "../components/PageHeader";

export function AnalysisPage() {
  return (
    <section className="page">
      <PageHeader
        title="Analisis Similarity"
        description="Unggah banyak notebook .ipynb, tinjau hasil validasi, lalu jalankan analisis TF-IDF dan cosine similarity."
      />
      <div className="placeholder-card">
        <p>Area unggah notebook belum aktif.</p>
        <p className="muted">
          Tahap validasi dan eksekusi analisis akan tersedia pada rilis
          berikutnya.
        </p>
      </div>
    </section>
  );
}
