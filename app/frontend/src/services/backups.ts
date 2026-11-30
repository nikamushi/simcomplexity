const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

export interface Backup {
  id: string;
  filename: string;
  created_at: string;
  size_bytes: number;
}

export async function fetchBackups(): Promise<Backup[]> {
  const response = await fetch(`${API_BASE_URL}/backups`);
  if (!response.ok) throw new Error("Daftar backup tidak dapat dimuat.");
  return (await response.json()) as Backup[];
}

export async function createBackup(): Promise<Backup> {
  const response = await fetch(`${API_BASE_URL}/backups`, { method: "POST" });
  if (!response.ok) throw new Error("Backup gagal dibuat.");
  return (await response.json()) as Backup;
}

export function backupDownloadUrl(backupId: string): string {
  return `${API_BASE_URL}/backups/${backupId}/download`;
}

export async function restoreBackup(file: File): Promise<{ restored: boolean; app_version: string }> {
  const form = new FormData();
  form.append("file", file, file.name);
  const response = await fetch(`${API_BASE_URL}/backups/restore`, { method: "POST", body: form });
  if (!response.ok) {
    let detail = `Restore gagal (${response.status}).`;
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string") detail = body.detail;
    } catch {
      // Keep generic detail.
    }
    throw new Error(detail);
  }
  return (await response.json()) as { restored: boolean; app_version: string };
}
