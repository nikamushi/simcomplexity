import { useEffect, useState } from "react";

import { PageHeader } from "../components/PageHeader";
import { fetchDatasets } from "../services/datasets";
import { createAnalysis, fetchAnalysisStatus, validateDataset } from "../services/analyses";
import { chartUrl, exportUrl, fetchCharts } from "../services/exports";
import type { Analysis, AnalysisValidation } from "../types/analysis";
import type { Dataset } from "../types/dataset";

export function AnalysisPage() {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [datasetId, setDatasetId] = useState("");
  const [validation, setValidation] = useState<AnalysisValidation | null>(null);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [charts, setCharts] = useState<string[]>([]);

  useEffect(() => {
    fetchDatasets().then((items) => {
      setDatasets(items);
      if (items[0]) setDatasetId(items[0].id);
    }).catch((caught) => setError(caught instanceof Error ? caught.message : "Gagal memuat dataset."));
  }, []);

  useEffect(() => {
    if (!analysis || !["pending", "processing"].includes(analysis.status)) return;

    let active = true;
    let polls = 0;
    const timer = window.setInterval(async () => {
      polls += 1;
      try {
        const current = await fetchAnalysisStatus(analysis.id);
        if (!active) return;
        setAnalysis(current);
        if (["completed", "failed"].includes(current.status) || polls >= 120) {
          window.clearInterval(timer);
        }
      } catch (caught) {
        if (active) setError(caught instanceof Error ? caught.message : "Gagal memeriksa status.");
        window.clearInterval(timer);
      }
    }, 1000);

    return () => {
      active = false;
      window.clearInterval(timer);
    };
  }, [analysis?.id, analysis?.status]);

  async function handleValidate() {
    if (!datasetId) return;
    setLoading(true);
    setError(null);
    try {
      setValidation(await validateDataset(datasetId));
      setAnalysis(null);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Validasi gagal.");
    } finally {
      setLoading(false);
    }
  }

  async function handleRun() {
    if (!datasetId) return;
    setLoading(true);
    setError(null);
    try {
      setAnalysis(await createAnalysis(datasetId));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Analisis gagal dijalankan.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (analysis?.status !== "completed") return;
    fetchCharts(analysis.id).then((value) => setCharts(value.charts)).catch(() => setCharts([]));
  }, [analysis?.id, analysis?.status]);

  const terminal = analysis?.status === "completed" || analysis?.status === "failed";

  return (
    <section className="page">
      <PageHeader
        title="Analisis Similarity"
        description="Pilih dataset tervalidasi, jalankan TF-IDF/cosine, dan pantau progress proses."
      />

      {error && <div className="panel panel--error" role="alert"><p>{error}</p></div>}

      <div className="dataset-toolbar">
        <label className="field">
          <span className="field__label">Dataset</span>
          <select className="field__control" value={datasetId} onChange={(event) => {
            setDatasetId(event.target.value);
            setValidation(null);
            setAnalysis(null);
          }}>
            {datasets.length === 0 && <option value="">Belum ada dataset</option>}
            {datasets.map((dataset) => <option key={dataset.id} value={dataset.id}>{dataset.name}</option>)}
          </select>
        </label>
        <div className="panel__actions">
          <button type="button" className="button button--secondary" disabled={!datasetId || loading} onClick={() => void handleValidate()}>
            Validasi dataset
          </button>
          <button type="button" className="button button--primary" disabled={!validation?.ready || loading} onClick={() => void handleRun()}>
            Jalankan analisis
          </button>
        </div>
      </div>

      {validation && (
        <div className="validation-grid" role="status">
          <p><strong>Dataset:</strong> {validation.dataset_name}</p>
          <p><strong>File:</strong> {validation.file_count}</p>
          <p><strong>Mahasiswa:</strong> {validation.student_count}</p>
          <p><strong>Status:</strong> {validation.ready ? "Siap dianalisis" : "Belum ada mahasiswa"}</p>
        </div>
      )}

      {analysis && (
        <section className="panel" aria-label="Status analisis">
          <h2 className="panel__title">Proses analisis</h2>
          <p><strong>Status:</strong> {analysis.status}</p>
          <p><strong>Tahap:</strong> {analysis.current_stage ?? "Menunggu"}</p>
          <div className="progress-track" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={analysis.progress}>
            <div className="progress-value" style={{ width: `${analysis.progress}%` }} />
          </div>
          <p>{analysis.progress}%</p>
          {analysis.status === "completed" && <p className="success-text">Analisis selesai.</p>}
          {analysis.status === "failed" && <p className="form-error" role="alert">Analisis gagal. Jalankan ulang dari tombol di atas.</p>}
          {terminal && analysis.completed_at && <p className="muted">Selesai pada {new Date(analysis.completed_at).toLocaleString("id-ID")}.</p>}

          {analysis.status === "completed" && (
            <div className="result-actions">
              <h3>Ekspor hasil</h3>
              <div className="panel__actions">
                <a className="button" href={exportUrl(analysis.id, "summary.csv")} download>CSV ringkasan</a>
                <a className="button" href={exportUrl(analysis.id, "pairs.csv")} download>CSV seluruh pasangan</a>
                <a className="button" href={exportUrl(analysis.id, "answers.csv")} download>CSV jawaban asli</a>
              </div>

              {charts.length > 0 && (
                <div className="chart-grid">
                  {charts.map((name) => (
                    <figure className="chart-card" key={name}>
                      <img src={chartUrl(analysis.id, name)} alt={name.replace(/_/g, " ")} />
                      <figcaption>
                        <span>{name.replace(/_/g, " ").replace(".png", "")}</span>
                        <a className="text-button" href={chartUrl(analysis.id, name)} download>Unduh PNG</a>
                      </figcaption>
                    </figure>
                  ))}
                </div>
              )}
            </div>
          )}
        </section>
      )}
    </section>
  );
}
