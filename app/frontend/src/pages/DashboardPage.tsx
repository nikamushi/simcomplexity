import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";

import { PageHeader } from "../components/PageHeader";
import { fetchDashboardDatasets, fetchDashboardHistory, fetchDashboardSummary } from "../services/dashboard";
import { chartUrl } from "../services/exports";
import { deleteHistory } from "../services/history";
import { createBackup, fetchBackups, backupDownloadUrl, restoreBackup, type Backup } from "../services/backups";
import type { Analysis } from "../types/analysis";
import type { Dataset } from "../types/dataset";

export function DashboardPage() {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [history, setHistory] = useState<Analysis[]>([]);
  const [summary, setSummary] = useState<Record<string, any> | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [pendingHistory, setPendingHistory] = useState<Analysis | null>(null);
  const [actionMessage, setActionMessage] = useState<string | null>(null);
  const [backups, setBackups] = useState<Backup[]>([]);
  const [restoreFile, setRestoreFile] = useState<File | null>(null);
  const [restoreConfirm, setRestoreConfirm] = useState(false);

  useEffect(() => {
    Promise.all([fetchDashboardDatasets(), fetchDashboardHistory()])
      .then(async ([datasetsValue, historyValue]) => {
        setDatasets(Array.isArray(datasetsValue) ? datasetsValue : []);
        setHistory(Array.isArray(historyValue) ? historyValue : []);
        const safeHistory = Array.isArray(historyValue) ? historyValue : [];
        const latest = safeHistory.find((item) => item.status === "completed" && item.result_path);
        if (latest) setSummary(await fetchDashboardSummary(latest.id));
      })
      .catch((caught) => setError(caught instanceof Error ? caught.message : "Gagal memuat dashboard."))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    fetchBackups()
      .then((items) => setBackups(Array.isArray(items) ? items : []))
      .catch(() => setBackups([]));
  }, []);

  async function handleCreateBackup() {
    try {
      const created = await createBackup();
      setBackups((items) => [created, ...items]);
      setActionMessage("Backup berhasil dibuat.");
    } catch (caught) {
      setActionMessage(caught instanceof Error ? caught.message : "Backup gagal dibuat.");
    }
  }

  async function handleRestore() {
    if (!restoreFile) return;
    try {
      const result = await restoreBackup(restoreFile);
      setRestoreConfirm(false);
      setRestoreFile(null);
      setActionMessage(result.restored ? "Backup berhasil dipulihkan. Muat ulang aplikasi." : "Restore gagal.");
    } catch (caught) {
      setRestoreConfirm(false);
      setActionMessage(caught instanceof Error ? caught.message : "Restore gagal.");
    }
  }

  const latestCompleted = useMemo(
    () => history.find((item) => item.status === "completed"),
    [history],
  );

  const totalStudents = datasets.reduce((sum, dataset) => sum + dataset.student_count, 0);
  const totalFiles = datasets.reduce((sum, dataset) => sum + dataset.file_count, 0);

  async function confirmDeleteHistory() {
    if (!pendingHistory) return;
    try {
      await deleteHistory(pendingHistory.id);
      setHistory((items) => items.filter((item) => item.id !== pendingHistory.id));
      setPendingHistory(null);
      setActionMessage("Riwayat dan folder hasil berhasil dihapus.");
    } catch (caught) {
      setActionMessage(caught instanceof Error ? caught.message : "Penghapusan riwayat gagal.");
      setPendingHistory(null);
    }
  }

  const highestPairs = useMemo(() => {
    if (!summary?.metadata?.groups) return [];
    return Object.entries(summary.metadata.groups).flatMap(([group, value]: [string, any]) =>
      (value.pairs ?? []).slice(0, 1).map((pair: any) => ({ group, ...pair })),
    ).sort((a, b) => b.similarity - a.similarity).slice(0, 6);
  }, [summary]);

  return (
    <section className="page">
      <PageHeader
        title="Dashboard"
        description="Ringkasan dataset, statistik similarity, grafik, pasangan tertinggi, dan riwayat analisis terbaru."
      />

      {loading && <p className="muted" role="status">Memuat dashboard...</p>}
      {error && <div className="panel panel--error" role="alert"><p>{error}</p></div>}

      {!loading && !error && datasets.length === 0 && (
        <div className="placeholder-card">
          <p>Belum ada dataset.</p>
          <p className="muted">Buat dataset dan unggah notebook pada halaman Analisis Similarity.</p>
          <Link className="button button--primary" to="/analisis-similarity">Ke Analisis Similarity</Link>
        </div>
      )}

      {actionMessage && <p className={actionMessage.includes("gagal") ? "form-error" : "success-text"} role="status">{actionMessage}</p>}

      {!loading && datasets.length > 0 && (
        <>
          <div className="summary-grid">
            <div className="summary-card"><p className="summary-card__label">Dataset</p><p className="summary-card__value">{datasets.length}</p></div>
            <div className="summary-card"><p className="summary-card__label">File notebook</p><p className="summary-card__value">{totalFiles}</p></div>
            <div className="summary-card"><p className="summary-card__label">Mahasiswa</p><p className="summary-card__value">{totalStudents}</p></div>
            <div className="summary-card"><p className="summary-card__label">Analisis selesai</p><p className="summary-card__value">{history.filter((item) => item.status === "completed").length}</p></div>
          </div>

          {latestCompleted ? (
            <>
              {summary && (
                <section aria-labelledby="stats-heading">
                  <h2 id="stats-heading" className="section-title">Statistik similarity</h2>
                  <div className="table-wrap">
                    <table className="student-table">
                      <thead><tr><th>Kelompok</th><th>Pasangan</th><th>Minimum</th><th>Maksimum</th><th>Rata-rata</th><th>Median</th><th>SD</th></tr></thead>
                      <tbody>
                        {(summary.summary ?? []).map((row: any) => (
                          <tr key={row.group}>
                            <td>{row.group}</td><td>{row.count}</td>
                            <td>{Number(row.minimum).toFixed(6)}</td><td>{Number(row.maximum).toFixed(6)}</td>
                            <td>{Number(row.average).toFixed(6)}</td><td>{Number(row.median).toFixed(6)}</td>
                            <td>{Number(row.standard_deviation).toFixed(6)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </section>
              )}

              <section aria-labelledby="chart-heading">
                <h2 id="chart-heading" className="section-title">Visualisasi hasil</h2>
                <div className="chart-grid">
                  {["similarity_distribution.png", "average_similarity.png"].map((name) => (
                    <figure className="chart-card" key={name}>
                      <img src={chartUrl(latestCompleted.id, name)} alt={name.replace(/_/g, " ")} />
                    </figure>
                  ))}
                </div>
              </section>

              {highestPairs.length > 0 && (
                <section aria-labelledby="highest-heading">
                  <h2 id="highest-heading" className="section-title">Pasangan similarity tertinggi</h2>
                  <div className="table-wrap">
                    <table className="student-table">
                      <thead><tr><th>Peringkat</th><th>Kelompok</th><th>NIM pertama</th><th>NIM kedua</th><th>Similarity</th></tr></thead>
                      <tbody>
                        {highestPairs.map((pair, index) => (
                          <tr key={`${pair.group}-${pair.pair_id}`}><td>{index + 1}</td><td>{pair.group}</td><td>{pair.nim_left}</td><td>{pair.nim_right}</td><td>{pair.similarity.toFixed(6)}</td></tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </section>
              )}
            </>
          ) : (
            <div className="placeholder-card"><p>Belum ada hasil analisis.</p><p className="muted">Jalankan analisis untuk mengisi dashboard.</p></div>
          )}

          <section aria-labelledby="backup-heading">
            <h2 id="backup-heading" className="section-title">Backup dan restore</h2>
            <div className="panel__actions">
              <button type="button" className="button button--primary" onClick={() => void handleCreateBackup()}>Buat backup</button>
              <label className="button">
                Pilih arsip restore
                <input type="file" accept=".zip,application/zip" style={{ display: "none" }} onChange={(event) => setRestoreFile(Array.from(event.target.files ?? [])[0] ?? null)} />
              </label>
              {restoreFile && <button type="button" className="button button--danger" onClick={() => setRestoreConfirm(true)}>Restore {restoreFile.name}</button>}
            </div>
            {backups.length === 0 ? <p className="muted">Belum ada backup.</p> : (
              <div className="table-wrap"><table className="student-table"><thead><tr><th>File</th><th>Dibuat</th><th>Ukuran</th><th>Aksi</th></tr></thead><tbody>{backups.map((backup) => (
                <tr key={backup.id}><td>{backup.filename}</td><td>{new Date(backup.created_at).toLocaleString("id-ID")}</td><td>{Math.round(backup.size_bytes / 1024)} KB</td><td><a className="text-button" href={backupDownloadUrl(backup.id)} download>Unduh</a></td></tr>
              ))}</tbody></table></div>
            )}
          </section>

          <section aria-labelledby="history-heading">
            <h2 id="history-heading" className="section-title">Riwayat terbaru</h2>
            {history.length === 0 ? <p className="muted">Belum ada riwayat analisis.</p> : (
              <div className="table-wrap">
                <table className="student-table">
                  <thead><tr><th>Dataset</th><th>Waktu</th><th>Mahasiswa</th><th>Status</th><th>Aksi</th></tr></thead>
                  <tbody>
                    {history.slice(0, 5).map((item) => (
                      <tr key={item.id}><td>{item.dataset_name_snapshot}</td><td>{new Date(item.created_at).toLocaleString("id-ID")}</td><td>{item.student_count_snapshot}</td><td>{item.status}</td><td>{item.result_path ? <Link to="/analisis-similarity">Buka</Link> : "—"} <button type="button" className="text-button text-button-danger" onClick={() => { setActionMessage(null); setPendingHistory(item); }}>Hapus</button></td></tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </>
      )}
      {restoreConfirm && restoreFile && (
        <div className="dialog-backdrop">
          <div role="dialog" aria-modal="true" aria-label="Konfirmasi restore" className="dialog">
            <h2>Pulihkan “{restoreFile.name}”?</h2>
            <p>Database dan hasil storage akan diganti. Restore ditolak jika ada analisis aktif.</p>
            <div className="dialog__actions">
              <button type="button" className="button" onClick={() => setRestoreConfirm(false)}>Batal</button>
              <button type="button" className="button button--danger" onClick={() => void handleRestore()}>Pulihkan backup</button>
            </div>
          </div>
        </div>
      )}

      {pendingHistory && (
        <div className="dialog-backdrop">
          <div role="dialog" aria-modal="true" aria-label="Konfirmasi hapus riwayat" className="dialog">
            <h2>Hapus riwayat “{pendingHistory.dataset_name_snapshot}”?</h2>
            <p>Record riwayat dan folder hasil analisis akan dihapus. Dataset sumber tidak ikut dihapus.</p>
            <div className="dialog__actions">
              <button type="button" className="button" onClick={() => setPendingHistory(null)}>Batal</button>
              <button type="button" className="button button--danger" onClick={() => void confirmDeleteHistory()}>Hapus riwayat</button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
