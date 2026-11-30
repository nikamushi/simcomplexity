export interface Pair {
  pair_id: string;
  nim_left: string;
  nim_right: string;
  similarity: number;
  rank: number;
}

export interface PairDetail extends Pair {
  group_id: string;
  tipe: "A1" | "A2";
  question: "Q1" | "Q2" | "Q3";
  answer_left: string;
  answer_right: string;
}
