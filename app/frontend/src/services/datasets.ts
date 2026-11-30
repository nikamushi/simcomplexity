import type { Dataset, DatasetInput } from "../types/dataset";
import type { UploadSummary } from "../types/upload";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

async function readError(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === "string") {
      return body.detail;
    }
  } catch {
    // Fall through to the generic message.
  }
  return `Permintaan gagal (${response.status}).`;
}

export async function fetchDatasets(): Promise<Dataset[]> {
  const response = await fetch(`${API_BASE_URL}/datasets`);

  if (!response.ok) {
    throw new Error(await readError(response));
  }

  return (await response.json()) as Dataset[];
}

export async function createDataset(payload: DatasetInput): Promise<Dataset> {
  const response = await fetch(`${API_BASE_URL}/datasets`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error(await readError(response));
  }

  return (await response.json()) as Dataset;
}

export async function deleteDataset(datasetId: string): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/datasets/${datasetId}`, {
    method: "DELETE",
  });

  if (!response.ok) {
    throw new Error(await readError(response));
  }
}

export async function uploadNotebooks(
  datasetId: string,
  files: File[],
): Promise<UploadSummary> {
  const body = new FormData();
  files.forEach((file) => body.append("files", file, file.name));

  const response = await fetch(`${API_BASE_URL}/datasets/${datasetId}/upload`, {
    method: "POST",
    body,
  });

  if (!response.ok) {
    throw new Error(await readError(response));
  }

  return (await response.json()) as UploadSummary;
}
