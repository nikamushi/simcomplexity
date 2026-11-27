import { Link } from "react-router-dom";

import { PageHeader } from "../components/PageHeader";

export function NotFoundPage() {
  return (
    <section className="page">
      <PageHeader
        title="Halaman tidak ditemukan"
        description="Alamat yang Anda buka tidak tersedia."
      />
      <p>
        <Link className="text-link" to="/">
          Kembali ke Dashboard
        </Link>
      </p>
    </section>
  );
}
