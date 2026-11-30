export interface Dataset {
  id: string;
  name: string;
  description: string | null;
  file_count: number;
  student_count: number;
  created_at: string;
  updated_at: string;
}

export interface DatasetInput {
  name: string;
  description?: string | null;
}
