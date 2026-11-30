export interface Student {
  id: string;
  nim: string;
  tipe: "A1" | "A2";
  q1_available: boolean;
  q2_available: boolean;
  q3_available: boolean;
  source_filename: string | null;
  created_at: string;
}

export interface StudentDetail extends Student {
  q1_answer: string;
  q2_answer: string;
  q3_answer: string;
}

export interface StudentPage {
  items: Student[];
  total: number;
  page: number;
  page_size: number;
}

export interface StudentFilters {
  search?: string;
  tipe?: "A1" | "A2" | "";
  completeness?: "complete" | "incomplete" | "";
  sort?: "nim" | "tipe" | "created_at";
  page?: number;
  page_size?: number;
}
