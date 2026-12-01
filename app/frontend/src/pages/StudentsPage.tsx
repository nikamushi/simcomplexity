import { useEffect, useMemo, useState } from "react";
import type { DragEvent, FormEvent } from "react";

import { PageHeader } from "../components/PageHeader";
import { useDatasets } from "../hooks/useDatasets";
import { uploadNotebooks } from "../services/datasets";
import { fetchStudentDetail, fetchStudents } from "../services/students";
import type { Dataset } from "../types/dataset";
import type { UploadSummary } from "../types/upload";
import type { Student, StudentDetail, StudentFilters, StudentPage } from "../types/student";

function formatDate(value: string): string {
  return new Intl.DateTimeFormat("id-ID", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(value));
}

function SummaryCard({ label, value }: { label: string; value: string }) {
  return (
    <div className="summary-card">
      <p className="summary-card__label">{label}</p>
      <p className="summary-card__value">{value}</p>
    </div>
  );
}

export function StudentsPage() {
  const { state, reload, create, remove } = useDatasets();
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [isCreating, setIsCreating] = useState(false);
  const [pendingDelete, setPendingDelete] = useState<Dataset | null>(null);
  const [formError, setFormError] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [uploadFiles, setUploadFiles] = useState<File[]>([]);
  const [uploadSummary, setUploadSummary] = useState<UploadSummary | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [isDragging, setIsDragging] = useState(false);
  const [studentFilters, setStudentFilters] = useState<StudentFilters>({
    page: 1,
    page_size: 20,
    sort: "nim",
  });
  const [studentPage, setStudentPage] = useState<StudentPage | null>(null);
  const [studentState, setStudentState] = useState<"loading" | "ready" | "error">("loading");
  const [studentError, setStudentError] = useState<string | null>(null);
  const [selectedStudent, setSelectedStudent] = useState<StudentDetail | null>(null);

  const selected = useMemo(() => {
    if (state.items.length === 0) {
      return null;
    }
    return (
      state.items.find((item) => item.id === selectedId) ?? state.items[0]
    );
  }, [state.items, selectedId]);

  useEffect(() => {
    if (selected) {
      void reloadStudents({ page: 1, page_size: 20, sort: "nim" });
      setStudentFilters({ page: 1, page_size: 20, sort: "nim" });
    }
  }, [selected?.id]);

  async function reloadStudents(filters = studentFilters) {
    if (!selected) return;
    setStudentState("loading");
    setStudentError(null);
    try {
      const page = await fetchStudents(selected.id, filters);
      setStudentPage(page);
      setStudentState("ready");
    } catch (error) {
      setStudentError(error instanceof Error ? error.message : "Gagal memuat mahasiswa.");
      setStudentState("error");
    }
  }

  async function openStudent(student: Student) {
    if (!selected) return;
    try {
      setSelectedStudent(await fetchStudentDetail(selected.id, student.id));
    } catch (error) {
      setActionError(error instanceof Error ? error.message : "Gagal memuat detail mahasiswa.");
    }
  }

  async function handleCreate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const name = String(form.get("name") ?? "").trim();
    const description = String(form.get("description") ?? "").trim();

    if (!name) {
      setFormError("Nama dataset wajib diisi.");
      return;
    }

    setFormError(null);
    try {
      const dataset = await create({
        name,
        description: description || null,
      });
      setSelectedId(dataset.id);
      setIsCreating(false);
    } catch (error) {
      setFormError(
        error instanceof Error ? error.message : "Gagal membuat dataset.",
      );
    }
  }

  function addUploadFiles(list: FileList | null) {
    const files = Array.from(list ?? []);
    const notebooks = files.filter((file) => file.name.toLowerCase().endsWith(".ipynb"));
    setUploadSummary(null);
    setActionError(
      notebooks.length === files.length
        ? null
        : "Hanya file .ipynb yang dapat diunggah.",
    );
    setUploadFiles(notebooks);
  }

  function handleDrop(event: DragEvent<HTMLDivElement>) {
    event.preventDefault();
    setIsDragging(false);
    addUploadFiles(event.dataTransfer.files);
  }

  async function handleUpload() {
    if (!selected || uploadFiles.length === 0) {
      return;
    }

    setActionError(null);
    setIsUploading(true);
    try {
      const summary = await uploadNotebooks(selected.id, uploadFiles);
      setUploadSummary(summary);
      setUploadFiles([]);
      await reload();
    } catch (error) {
      setActionError(
        error instanceof Error ? error.message : "Gagal mengunggah notebook.",
      );
    } finally {
      setIsUploading(false);
    }
  }

  async function handleDelete() {
    if (!pendingDelete) {
      return;
    }

    setActionError(null);
    try {
      await remove(pendingDelete.id);
      setSelectedId(null);
      setPendingDelete(null);
    } catch (error) {
      setActionError(
        error instanceof Error ? error.message : "Gagal menghapus dataset.",
      );
    }
  }

  return (
    <section className="page">
      <PageHeader
        title="Data Mahasiswa"
        description="Kelola dataset dan lihat mahasiswa yang berhasil diekstrak dari notebook."
      />

      <div className="dataset-toolbar">
        {state.items.length > 0 ? (
          <label className="field">
            <span className="field__label">Dataset</span>
            <select
              className="field__control"
              value={selected?.id ?? ""}
              onChange={(event) => setSelectedId(event.target.value)}
            >
              {state.items.map((dataset) => (
                <option key={dataset.id} value={dataset.id}>
                  {dataset.name}
                </option>
              ))}
            </select>
          </label>
        ) : (
          <p className="muted">Belum ada dataset.</p>
        )}

        <button
          type="button"
          className="button button--primary"
          onClick={() => {
            setFormError(null);
            setIsCreating((open) => !open);
          }}
        >
          {isCreating ? "Batal" : "Tambah Dataset"}
        </button>
      </div>

      {isCreating && (
        <form className="panel" onSubmit={handleCreate} aria-label="Form dataset">
          <h2 className="panel__title">Dataset baru</h2>
          <label className="field">
            <span className="field__label">Nama dataset</span>
            <input
              className="field__control"
              name="name"
              maxLength={200}
              required
              autoFocus
              placeholder="Contoh: UTS A1 2025"
            />
          </label>
          <label className="field">
            <span className="field__label">Deskripsi (opsional)</span>
            <input
              className="field__control"
              name="description"
              placeholder="Kelas, mata kuliah, atau catatan singkat"
            />
          </label>
          {formError && (
            <p className="form-error" role="alert">
              {formError}
            </p>
          )}
          <div className="panel__actions">
            <button type="submit" className="button button--primary">
              Simpan dataset
            </button>
          </div>
        </form>
      )}

      {state.phase === "loading" && (
        <p className="muted" role="status">
          Memuat dataset...
        </p>
      )}

      {state.phase === "error" && (
        <div className="panel panel--error" role="alert">
          <p>{state.message}</p>
          <div className="panel__actions">
            <button
              type="button"
              className="button"
              onClick={() => void reload()}
            >
              Coba lagi
            </button>
          </div>
        </div>
      )}

      {actionError && (
        <p className="form-error" role="alert">
          {actionError}
        </p>
      )}

      {state.phase === "ready" && state.items.length === 0 && (
        <div className="placeholder-card">
          <p>Belum ada dataset.</p>
          <p className="muted">
            Buat dataset terlebih dahulu, lalu unggah notebook pada tahap
            berikutnya.
          </p>
        </div>
      )}

      {selected && (
        <>
          <section className="panel upload-panel" aria-labelledby="upload-heading">
            <h2 id="upload-heading" className="panel__title">Unggah notebook</h2>
            <p className="muted">
              Pilih satu atau beberapa file .ipynb untuk {selected.name}. File rusak dilewati tanpa menghentikan batch.
            </p>
            <div
              className={`upload-dropzone ${isDragging ? "upload-dropzone--active" : ""}`}
              onDragEnter={(event) => {
                event.preventDefault();
                setIsDragging(true);
              }}
              onDragOver={(event) => event.preventDefault()}
              onDragLeave={() => setIsDragging(false)}
              onDrop={handleDrop}
            >
              <p className="upload-dropzone__title">Tarik file notebook ke sini</p>
              <p className="muted">
                Format .ipynb, bisa lebih dari satu file. File rusak dilewati.
              </p>
              <label className="button">
                Pilih file
                <input
                  className="visually-hidden"
                  type="file"
                  aria-label="File notebook"
                  accept=".ipynb,.IPYNB"
                  multiple
                  onChange={(event) => addUploadFiles(event.target.files)}
                />
              </label>
            </div>

            {uploadFiles.length > 0 && (
              <ul className="file-list" aria-label="File notebook dipilih">
                {uploadFiles.map((file) => (
                  <li key={`${file.name}-${file.size}-${file.lastModified}`}>
                    <span className="file-list__name">{file.name}</span>
                    <span className="file-list__size">{Math.max(1, Math.round(file.size / 1024))} KB</span>
                  </li>
                ))}
              </ul>
            )}

            <div className="panel__actions">
              <button
                type="button"
                className="button button--primary"
                disabled={uploadFiles.length === 0 || isUploading}
                onClick={() => void handleUpload()}
              >
                {isUploading ? "Memvalidasi..." : "Unggah dan validasi"}
              </button>
            </div>
          </section>

          {uploadSummary && (
            <section className="panel" aria-labelledby="upload-summary-heading">
              <h2 id="upload-summary-heading" className="panel__title">Ringkasan validasi</h2>
              <div className="summary-grid">
                <SummaryCard label="File diterima" value={String(uploadSummary.files_received)} />
                <SummaryCard label="Mahasiswa valid" value={String(uploadSummary.files_accepted)} />
                <SummaryCard label="Duplikat" value={String(uploadSummary.duplicates)} />
                <SummaryCard label="File bermasalah" value={String(uploadSummary.invalid_files)} />
              </div>
              <div className="validation-grid">
                <p><strong>A1:</strong> {uploadSummary.type_distribution.A1 ?? 0}</p>
                <p><strong>A2:</strong> {uploadSummary.type_distribution.A2 ?? 0}</p>
                <p><strong>Q1 lengkap:</strong> {uploadSummary.completeness.Q1 ?? 0}</p>
                <p><strong>Q2 lengkap:</strong> {uploadSummary.completeness.Q2 ?? 0}</p>
                <p><strong>Q3 lengkap:</strong> {uploadSummary.completeness.Q3 ?? 0}</p>
              </div>
              {uploadSummary.issues.length > 0 && (
                <div>
                  <h3 className="issue-heading">Daftar masalah</h3>
                  <ul className="issue-list">
                    {uploadSummary.issues.map((issue, index) => (
                      <li key={`${issue.filename}-${index}`}>
                        <strong>{issue.filename}</strong>: {issue.message}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </section>
          )}

          <section aria-labelledby="dataset-summary-heading">
            <h2 id="dataset-summary-heading" className="section-title">
              Ringkasan {selected.name}
            </h2>
            <p className="muted">
              Dibuat {formatDate(selected.created_at)}
              {selected.description ? ` · ${selected.description}` : ""}
            </p>
            <div className="summary-grid">
              <SummaryCard label="File notebook" value={String(selected.file_count)} />
              <SummaryCard
                label="Mahasiswa"
                value={String(selected.student_count)}
              />
              <SummaryCard label="Tipe A1" value="—" />
              <SummaryCard label="Tipe A2" value="—" />
            </div>
            <p className="muted">
              Distribusi A1/A2 dan kelengkapan jawaban terisi setelah notebook
              diunggah.
            </p>
          </section>

          <section aria-labelledby="student-table-heading">
            <h2 id="student-table-heading" className="section-title">
              Daftar mahasiswa
            </h2>

            <div className="student-filter-grid">
              <label className="field">
                <span className="field__label">Cari NIM</span>
                <input
                  className="field__control"
                  value={studentFilters.search ?? ""}
                  onChange={(event) => {
                    const next = { ...studentFilters, search: event.target.value, page: 1 };
                    setStudentFilters(next);
                    void reloadStudents(next);
                  }}
                  placeholder="Contoh: 2511102441008"
                />
              </label>
              <label className="field">
                <span className="field__label">Tipe</span>
                <select
                  className="field__control"
                  value={studentFilters.tipe ?? ""}
                  onChange={(event) => {
                    const next = { ...studentFilters, tipe: event.target.value as StudentFilters["tipe"], page: 1 };
                    setStudentFilters(next);
                    void reloadStudents(next);
                  }}
                >
                  <option value="">Semua</option>
                  <option value="A1">A1</option>
                  <option value="A2">A2</option>
                </select>
              </label>
              <label className="field">
                <span className="field__label">Kelengkapan</span>
                <select
                  className="field__control"
                  value={studentFilters.completeness ?? ""}
                  onChange={(event) => {
                    const next = { ...studentFilters, completeness: event.target.value as StudentFilters["completeness"], page: 1 };
                    setStudentFilters(next);
                    void reloadStudents(next);
                  }}
                >
                  <option value="">Semua</option>
                  <option value="complete">Lengkap Q1-Q3</option>
                  <option value="incomplete">Ada yang kosong</option>
                </select>
              </label>
              <label className="field">
                <span className="field__label">Urutkan</span>
                <select
                  className="field__control"
                  value={studentFilters.sort ?? "nim"}
                  onChange={(event) => {
                    const next = { ...studentFilters, sort: event.target.value as StudentFilters["sort"], page: 1 };
                    setStudentFilters(next);
                    void reloadStudents(next);
                  }}
                >
                  <option value="nim">NIM</option>
                  <option value="tipe">Tipe</option>
                  <option value="created_at">Waktu impor</option>
                </select>
              </label>
            </div>

            {studentState === "loading" && <p className="muted" role="status">Memuat mahasiswa...</p>}
            {studentState === "error" && (
              <div className="panel panel--error" role="alert">
                <p>{studentError}</p>
                <button type="button" className="button" onClick={() => void reloadStudents()}>
                  Coba lagi
                </button>
              </div>
            )}
            {studentState === "ready" && studentPage?.items?.length === 0 && (
              <div className="placeholder-card">
                <p>Belum ada mahasiswa yang cocok.</p>
                <p className="muted">Unggah notebook atau ubah pencarian dan filter.</p>
              </div>
            )}
            {studentState === "ready" && studentPage && Array.isArray(studentPage.items) && studentPage.items.length > 0 && (
              <>
                <div className="table-wrap">
                  <table className="student-table">
                    <thead>
                      <tr>
                        <th>NIM</th>
                        <th>Tipe</th>
                        <th>Q1</th>
                        <th>Q2</th>
                        <th>Q3</th>
                        <th>Aksi</th>
                      </tr>
                    </thead>
                    <tbody>
                      {studentPage.items.map((student) => (
                        <tr key={student.id}>
                          <td>{student.nim}</td>
                          <td><span className={`badge badge--${student.tipe.toLowerCase()}`}>{student.tipe}</span></td>
                          <td>{student.q1_available ? "Tersedia" : "Kosong"}</td>
                          <td>{student.q2_available ? "Tersedia" : "Kosong"}</td>
                          <td>{student.q3_available ? "Tersedia" : "Kosong"}</td>
                          <td>
                            <button type="button" className="text-button" onClick={() => void openStudent(student)}>
                              Detail
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                <div className="pagination">
                  <button
                    type="button"
                    className="button"
                    disabled={studentPage.page <= 1}
                    onClick={() => {
                      const next = { ...studentFilters, page: studentPage.page - 1 };
                      setStudentFilters(next);
                      void reloadStudents(next);
                    }}
                  >
                    Sebelumnya
                  </button>
                  <span>Halaman {studentPage.page} · {studentPage.total} mahasiswa</span>
                  <button
                    type="button"
                    className="button"
                    disabled={studentPage.page * studentPage.page_size >= studentPage.total}
                    onClick={() => {
                      const next = { ...studentFilters, page: studentPage.page + 1 };
                      setStudentFilters(next);
                      void reloadStudents(next);
                    }}
                  >
                    Berikutnya
                  </button>
                </div>
              </>
            )}
          </section>

          {selectedStudent && (
            <aside className="student-detail" role="dialog" aria-label="Detail mahasiswa">
              <button type="button" className="text-button detail-close" onClick={() => setSelectedStudent(null)}>
                Tutup
              </button>
              <h2>Mahasiswa {selectedStudent.nim}</h2>
              <p><strong>Tipe:</strong> {selectedStudent.tipe}</p>
              <p><strong>File sumber:</strong> {selectedStudent.source_filename ?? "Tidak tersedia"}</p>
              <div className="answer-detail"><h3>Q1</h3><p>{selectedStudent.q1_answer || "Jawaban kosong"}</p></div>
              <div className="answer-detail"><h3>Q2</h3><p>{selectedStudent.q2_answer || "Jawaban kosong"}</p></div>
              <div className="answer-detail"><h3>Q3</h3><p>{selectedStudent.q3_answer || "Jawaban kosong"}</p></div>
            </aside>
          )}

          <div className="danger-zone">
            <button
              type="button"
              className="button button--danger"
              onClick={() => {
                setActionError(null);
                setPendingDelete(selected);
              }}
            >
              Hapus dataset
            </button>
          </div>
        </>
      )}

      {pendingDelete && (
        <div className="dialog-backdrop">
          <div
            role="dialog"
            aria-modal="true"
            aria-labelledby="delete-dataset-title"
            className="dialog"
          >
            <h2 id="delete-dataset-title">Hapus dataset “{pendingDelete.name}”?</h2>
            <ul className="dialog__list">
              <li>Data keanggotaan mahasiswa pada dataset ini akan dihapus.</li>
              <li>Riwayat analisis yang sudah dibuat tetap tersedia.</li>
              <li>Snapshot metadata dataset pada riwayat analisis dipertahankan.</li>
            </ul>
            <div className="dialog__actions">
              <button
                type="button"
                className="button"
                onClick={() => setPendingDelete(null)}
              >
                Batal
              </button>
              <button
                type="button"
                className="button button--danger"
                onClick={() => void handleDelete()}
              >
                Hapus dataset
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
