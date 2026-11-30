import type { Analysis } from "../types/analysis";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

export async function fetchHistory(): Promise<Analysis[]> {
  const response = await fetch(`${API_BASE_URL}/analyses`);
  if (!response.ok) throw new Error("Riwayat analisis tidak dapat dimuat.");
  return (await response.json()) as Analysis[];
}

export async function deleteHistory(analysisId: string): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/analyses/${analysisId}`, { method: "DELETE" });
  if (!response.ok) {
    let detail = `Penghapusan gagal (${response.status}).`;
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string") detail = body.detail;
    } catch {
      // Keep generic detail.
    }
    throw new Error(detail);
  }
}
