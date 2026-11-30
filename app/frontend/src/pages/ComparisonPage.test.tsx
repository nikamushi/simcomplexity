import { afterEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";

import { ComparisonPage } from "./ComparisonPage";

function response(body: unknown, ok = true) {
  return { ok, status: ok ? 200 : 500, json: async () => body } as Response;
}

afterEach(() => vi.unstubAllGlobals());

describe("ComparisonPage", () => {
  it("shows valid tabs and ranked pairs, then opens original answers", async () => {
    const user = userEvent.setup();
    const pair = { pair_id: "001__002", nim_left: "001", nim_right: "002", similarity: 0.875, rank: 1 };

    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce(response([{ id:"a1", dataset_id:"d1", dataset_name_snapshot:"UTS", status:"completed", progress:100, current_stage:"Selesai", file_count_snapshot:43, student_count_snapshot:63, result_path:"analyses/a1", created_at:"2026-01-01T00:00:00Z", started_at:null, completed_at:"2026-01-01T00:01:00Z" }]))
      .mockResolvedValueOnce(response([pair]))
      .mockResolvedValueOnce(response({
        ...pair,
        group_id:"A1_Q1",
        tipe:"A1",
        question:"Q1",
        answer_left:"Jawaban pertama",
        answer_right:"Jawaban kedua",
      })));

    render(<ComparisonPage />);

    expect(await screen.findByRole("button", { name: "A1" })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Q1" })).toBeInTheDocument();
    expect(await screen.findByText("0.875000")).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Detail" }));

    expect(await screen.findByText("Jawaban pertama")).toBeInTheDocument();
    expect(screen.getByText("Jawaban kedua")).toBeInTheDocument();
    expect(screen.getByText(/A1_Q1/i)).toBeInTheDocument();
  });

  it("shows empty state when no analysis completed", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValueOnce(response([])));

    render(<ComparisonPage />);

    expect(await screen.findByText(/belum ada pasangan untuk kelompok ini/i)).toBeInTheDocument();
  });
});
