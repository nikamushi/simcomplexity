import type { StudentDetail, StudentFilters, StudentPage } from "../types/student";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

async function readError(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === "string") return body.detail;
  } catch {
    // Use the generic status message below.
  }
  return `Permintaan gagal (${response.status}).`;
}

export async function fetchStudents(
  datasetId: string,
  filters: StudentFilters,
): Promise<StudentPage> {
  const params = new URLSearchParams();
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== undefined && value !== "") params.set(key, String(value));
  });

  const response = await fetch(
    `${API_BASE_URL}/datasets/${datasetId}/students?${params.toString()}`,
  );
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as StudentPage;
}

export async function fetchStudentDetail(
  datasetId: string,
  studentId: string,
): Promise<StudentDetail> {
  const response = await fetch(
    `${API_BASE_URL}/datasets/${datasetId}/students/${studentId}`,
  );
  if (!response.ok) throw new Error(await readError(response));
  return (await response.json()) as StudentDetail;
}
