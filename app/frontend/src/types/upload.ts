import type { Dataset } from "./dataset";

export interface UploadIssue {
  filename: string;
  message: string;
}

export interface UploadSummary {
  files_received: number;
  files_accepted: number;
  students_created: number;
  duplicates: number;
  invalid_files: number;
  type_distribution: Record<string, number>;
  completeness: Record<string, number>;
  issues: UploadIssue[];
  dataset: Dataset;
}
