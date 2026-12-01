import { useState } from "react";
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
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div className="app-shell">
      <a className="skip-link" href="#main-content">Lewati ke konten</a>
      <button
        type="button"
        className="mobile-menu-button"
        aria-expanded={menuOpen}
        aria-controls="app-sidebar"
        onClick={() => setMenuOpen((open) => !open)}
      >
        {menuOpen ? "Tutup menu" : "Menu"}
      </button>
      {menuOpen && (
        <button
          type="button"
          className="nav-scrim"
          aria-label="Tutup navigasi"
          onClick={() => setMenuOpen(false)}
        />
      )}
      <aside id="app-sidebar" className={`app-sidebar ${menuOpen ? "app-sidebar--open" : ""}`}>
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
              onClick={() => setMenuOpen(false)}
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

      <main id="main-content" className="app-main" tabIndex={-1}>
        <Outlet />
      </main>
    </div>
  );
}
