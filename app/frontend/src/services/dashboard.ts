import type { Dataset } from "../types/dataset";
import type { Analysis } from "../types/analysis";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

async function readJson<T>(url: string): Promise<T> {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Permintaan gagal (${response.status}).`);
  return (await response.json()) as T;
}

export function fetchDashboardDatasets(): Promise<Dataset[]> {
  return readJson<Dataset[]>(`${API_BASE_URL}/datasets`);
}

export function fetchDashboardHistory(): Promise<Analysis[]> {
  return readJson<Analysis[]>(`${API_BASE_URL}/analyses`);
}

export async function fetchDashboardSummary(analysisId: string): Promise<Record<string, any>> {
  return readJson<Record<string, any>>(`${API_BASE_URL}/analyses/${analysisId}/summary`);
}
