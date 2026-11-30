export interface Analysis {
  id: string;
  dataset_id: string | null;
  dataset_name_snapshot: string;
  status: "pending" | "processing" | "completed" | "failed";
  progress: number;
  current_stage: string | null;
  file_count_snapshot: number;
  student_count_snapshot: number;
  result_path: string | null;
  created_at: string;
  started_at: string | null;
  completed_at: string | null;
}

export interface AnalysisValidation {
  dataset_id: string;
  dataset_name: string;
  student_count: number;
  file_count: number;
  ready: boolean;
}
