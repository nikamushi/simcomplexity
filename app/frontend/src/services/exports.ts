const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

export interface ChartList {
  charts: string[];
}

export async function fetchCharts(analysisId: string): Promise<ChartList> {
  const response = await fetch(`${API_BASE_URL}/analyses/${analysisId}/charts`);
  if (!response.ok) throw new Error("Daftar grafik tidak tersedia.");
  return (await response.json()) as ChartList;
}

export function chartUrl(analysisId: string, name: string): string {
  return `${API_BASE_URL}/analyses/${analysisId}/charts/${encodeURIComponent(name)}`;
}

export function exportUrl(analysisId: string, name: string): string {
  return `${API_BASE_URL}/analyses/${analysisId}/exports/${encodeURIComponent(name)}`;
}
