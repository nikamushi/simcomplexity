import { useEffect, useMemo, useState } from "react";

import { PageHeader } from "../components/PageHeader";
import { fetchDashboardHistory } from "../services/dashboard";
import { fetchPairDetail, fetchPairs } from "../services/comparison";
import type { Analysis } from "../types/analysis";
import type { Pair, PairDetail } from "../types/comparison";

const VALID_TYPE = ["A1", "A2"] as const;
const VALID_QUESTIONS = ["Q1", "Q2", "Q3"] as const;

export function ComparisonPage() {
  const [history, setHistory] = useState<Analysis[]>([]);
  const [analysisId, setAnalysisId] = useState("");
  const [type, setType] = useState<(typeof VALID_TYPE)[number]>("A1");
  const [question, setQuestion] = useState<(typeof VALID_QUESTIONS)[number]>("Q1");
  const [pairs, setPairs] = useState<Pair[]>([]);
  const [selected, setSelected] = useState<PairDetail | null>(null);
  const [search, setSearch] = useState("");
  const [sort, setSort] = useState<"desc" | "asc">("desc");
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const pageSize = 20;

  useEffect(() => {
    fetchDashboardHistory()
      .then((items) => {
        const completed = Array.isArray(items) ? items.filter((item) => item.status === "completed") : [];
        setHistory(completed);
        if (completed[0]) setAnalysisId(completed[0].id);
      })
      .catch((caught) => setError(caught instanceof Error ? caught.message : "Gagal memuat riwayat."))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (!analysisId) return;
    setLoading(true);
    setError(null);
    setSelected(null);
    const groupId = `${type}_${question}`;
    fetchPairs(analysisId, groupId)
      .then(setPairs)
      .catch((caught) => setError(caught instanceof Error ? caught.message : "Gagal memuat pasangan."))
      .finally(() => setLoading(false));
  }, [analysisId, type, question]);

  const filtered = useMemo(() => {
    const term = search.trim();
    return pairs
      .filter((pair) => !term || pair.nim_left.includes(term) || pair.nim_right.includes(term))
      .sort((a, b) => sort === "desc" ? b.similarity - a.similarity : a.similarity - b.similarity);
  }, [pairs, search, sort]);

  const pageCount = Math.max(1, Math.ceil(filtered.length / pageSize));
  const visible = filtered.slice((page - 1) * pageSize, page * pageSize);

  useEffect(() => setPage(1), [search, sort, type, question, analysisId]);

  useEffect(() => {
    if (!selected) return;
    const closeOnEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") setSelected(null);
    };
    document.addEventListener("keydown", closeOnEscape);
    return () => document.removeEventListener("keydown", closeOnEscape);
  }, [selected]);

  async function openPair(pair: Pair) {
    if (!analysisId) return;
    try {
      setSelected(await fetchPairDetail(analysisId, `${type}_${question}`, pair.pair_id));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Gagal memuat detail pasangan.");
    }
  }

  return (
    <section className="page">
      <PageHeader
        title="Perbandingan Jawaban"
        description="Bandingkan dua jawaban asli berdampingan dan telusuri ranking pasangan per kelompok."
      />

      <div className="dataset-toolbar">
        <label className="field">
          <span className="field__label">Analisis</span>
          <select className="field__control" value={analysisId} onChange={(event) => setAnalysisId(event.target.value)}>
            {history.length === 0 && <option value="">Belum ada analisis selesai</option>}
            {history.map((item) => (
              <option key={item.id} value={item.id}>{item.dataset_name_snapshot}</option>
            ))}
          </select>
        </label>
        <div>
          <span className="field__label">Algoritma</span>
          <div className="tab-row">
            {VALID_TYPE.map((value) => (
              <button key={value} type="button" className={`tab-button ${type === value ? "tab-button--active" : ""}`} onClick={() => setType(value)}>{value}</button>
            ))}
          </div>
        </div>
      </div>

      <div className="tab-row" aria-label="Soal">
        {VALID_QUESTIONS.map((value) => (
          <button key={value} type="button" className={`tab-button ${question === value ? "tab-button--active" : ""}`} onClick={() => setQuestion(value)}>{value}</button>
        ))}
      </div>

      <div className="student-filter-grid">
        <label className="field">
          <span className="field__label">Cari NIM</span>
          <input className="field__control" value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Cari NIM kiri atau kanan" />
        </label>
        <label className="field">
          <span className="field__label">Urut similarity</span>
          <select className="field__control" value={sort} onChange={(event) => setSort(event.target.value as "desc" | "asc")}>
            <option value="desc">Tertinggi</option>
            <option value="asc">Terendah</option>
          </select>
        </label>
      </div>

      {!loading && !error && (
        <p className="muted">
          {filtered.length} pasangan pada kelompok {type}_{question}.
        </p>
      )}

      {loading && <p className="muted" role="status">Memuat pasangan...</p>}
      {error && <div className="panel panel--error" role="alert"><p>{error}</p></div>}

      {!loading && !error && visible.length === 0 && (
        <div className="placeholder-card"><p>Belum ada pasangan untuk kelompok ini.</p><p className="muted">Jalankan analisis atau ubah tab algoritma/soal.</p></div>
      )}

      {!loading && visible.length > 0 && (
        <div className="table-wrap">
          <table className="student-table">
            <thead><tr><th>Peringkat</th><th>NIM pertama</th><th>NIM kedua</th><th>Similarity</th><th>Aksi</th></tr></thead>
            <tbody>
              {visible.map((pair) => (
                <tr key={pair.pair_id}>
                  <td>{pair.rank}</td><td>{pair.nim_left}</td><td>{pair.nim_right}</td>
                  <td>
                    <div className="similarity-cell">
                      <span className="similarity-value">{pair.similarity.toFixed(6)}</span>
                      <span className="similarity-bar" aria-hidden="true">
                        <span
                          className="similarity-bar__fill"
                          style={{ width: `${Math.min(100, Math.max(0, pair.similarity * 100))}%` }}
                        />
                      </span>
                    </div>
                  </td>
                  <td><button type="button" className="text-button" onClick={() => void openPair(pair)}>Detail</button></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {!loading && filtered.length > 0 && (
        <div className="pagination">
          <button type="button" className="button" disabled={page <= 1} onClick={() => setPage((value) => value - 1)}>Sebelumnya</button>
          <span>Halaman {page} dari {pageCount}</span>
          <button type="button" className="button" disabled={page >= pageCount} onClick={() => setPage((value) => value + 1)}>Berikutnya</button>
        </div>
      )}

      {selected && (
        <div
          className="comparison-overlay"
          onMouseDown={(event) => {
            if (event.target === event.currentTarget) setSelected(null);
          }}
        >
          <section
            className="comparison-detail"
            role="dialog"
            aria-modal="true"
            aria-label="Detail pasangan"
          >
            <div className="comparison-header">
              <h2>Detail pasangan</h2>
              <button
                type="button"
                className="text-button"
                autoFocus
                onClick={() => setSelected(null)}
              >
                Tutup
              </button>
            </div>
            <div className="comparison-meta">
              <p><strong>Kelompok:</strong> {selected.group_id}</p>
              <p><strong>Similarity:</strong> {selected.similarity.toFixed(6)}</p>
            </div>
            <div className="answer-comparison-grid">
              <article className="answer-detail"><h3>{selected.nim_left}</h3><p>{selected.answer_left || "Jawaban kosong"}</p></article>
              <article className="answer-detail"><h3>{selected.nim_right}</h3><p>{selected.answer_right || "Jawaban kosong"}</p></article>
            </div>
          </section>
        </div>
      )}
    </section>
  );
}
