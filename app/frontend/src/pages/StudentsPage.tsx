import { PageHeader } from "../components/PageHeader";

export function StudentsPage() {
  return (
    <section className="page">
      <PageHeader
        title="Data Mahasiswa"
        description="Pilih dataset, lalu telusuri NIM, tipe A1/A2, dan kelengkapan jawaban Q1–Q3."
      />
      <div className="placeholder-card">
        <p>Belum ada dataset.</p>
        <p className="muted">
          Dataset akan muncul di sini setelah notebook divalidasi.
        </p>
      </div>
    </section>
  );
}
