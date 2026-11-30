import type { Analysis, AnalysisValidation } from "../types/analysis";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

async function readError(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === "string") return body.detail;
  } catch {
    // Use a generic status message.
  }
  return `Permintaan gagal (${response.status}).`;
}

export async function validateDataset(datasetId: string): Promise<AnalysisValidation> {
  const response = await fetch(`${API_BASE_URL}/analyses/validate?dataset_id=${encodeURIComponent(datasetId)}`, {
    method: "POST",
  });
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as AnalysisValidation;
}

export async function createAnalysis(datasetId: string): Promise<Analysis> {
  const response = await fetch(`${API_BASE_URL}/analyses?dataset_id=${encodeURIComponent(datasetId)}`, {
    method: "POST",
  });
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as Analysis;
}

export async function fetchAnalysisStatus(analysisId: string): Promise<Analysis> {
  const response = await fetch(`${API_BASE_URL}/analyses/${analysisId}/status`);
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as Analysis;
}
