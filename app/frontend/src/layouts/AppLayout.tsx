import { NavLink, Outlet } from "react-router-dom";

import { HealthStatus } from "../components/HealthStatus";

const navigation = [
  { to: "/", label: "Dashboard", end: true },
  { to: "/data-mahasiswa", label: "Data Mahasiswa" },
  { to: "/analisis-similarity", label: "Analisis Similarity" },
  { to: "/perbandingan-jawaban", label: "Perbandingan Jawaban" },
  { to: "/tentang-penelitian", label: "Tentang Penelitian" },
];

export function AppLayout() {
  return (
    <div className="app-shell">
      <aside className="app-sidebar">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true">
            SC
          </span>
          <div>
            <p className="brand-name">SimComplexity</p>
            <p className="brand-tagline">Eksplorasi similarity lokal</p>
          </div>
        </div>

        <nav className="main-nav" aria-label="Navigasi utama">
          {navigation.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.end}
              className={({ isActive }) =>
                isActive ? "nav-link nav-link--active" : "nav-link"
              }
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        <HealthStatus />
      </aside>

      <main className="app-main">
        <Outlet />
      </main>
    </div>
  );
}
