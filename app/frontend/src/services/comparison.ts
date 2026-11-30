import type { Pair, PairDetail } from "../types/comparison";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

async function readError(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === "string") return body.detail;
  } catch {
    // fallback
  }
  return `Permintaan gagal (${response.status}).`;
}

export async function fetchPairs(analysisId: string, groupId: string): Promise<Pair[]> {
  const response = await fetch(`${API_BASE_URL}/analyses/${analysisId}/groups/${groupId}/pairs`);
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as Pair[];
}

export async function fetchPairDetail(analysisId: string, groupId: string, pairId: string): Promise<PairDetail> {
  const response = await fetch(`${API_BASE_URL}/analyses/${analysisId}/groups/${groupId}/pairs/${encodeURIComponent(pairId)}`);
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as PairDetail;
}
