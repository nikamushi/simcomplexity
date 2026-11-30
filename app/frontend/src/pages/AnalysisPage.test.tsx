import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";

import { AnalysisPage } from "./AnalysisPage";

const dataset = {
  id: "d1",
  name: "UTS A1",
  description: null,
  file_count: 43,
  student_count: 29,
  created_at: "2026-01-05T08:00:00Z",
  updated_at: "2026-01-05T08:00:00Z",
};

function response(body: unknown, ok = true) {
  return { ok, status: ok ? 200 : 500, json: async () => body } as Response;
}

beforeEach(() => {
  vi.useFakeTimers({ shouldAdvanceTime: true });
});

afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

describe("AnalysisPage", () => {
  it("validates the selected dataset before enabling run", async () => {
    const user = userEvent.setup();
    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce(response([dataset]))
      .mockResolvedValueOnce(response({
        dataset_id: "d1",
        dataset_name: "UTS A1",
        student_count: 29,
        file_count: 43,
        ready: true,
      })));

    render(<AnalysisPage />);

    await user.click(await screen.findByRole("button", { name: /validasi dataset/i }));

    expect(await screen.findByText(/siap dianalisis/i)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /jalankan analisis/i })).toBeEnabled();
  });

  it("starts, polls, and stops on completion", async () => {
    const user = userEvent.setup();
    const pending = {
      id: "a1",
      dataset_id: "d1",
      dataset_name_snapshot: "UTS A1",
      status: "processing",
      progress: 40,
      current_stage: "TF-IDF kelompok",
      file_count_snapshot: 43,
      student_count_snapshot: 29,
      result_path: null,
      created_at: "2026-01-05T08:00:00Z",
      started_at: "2026-01-05T08:00:01Z",
      completed_at: null,
    };
    const completed = { ...pending, status: "completed", progress: 100, current_stage: "Selesai", completed_at: "2026-01-05T08:01:00Z", result_path: "analyses/a1" };

    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce(response([dataset]))
      .mockResolvedValueOnce(response({ dataset_id: "d1", dataset_name: "UTS A1", student_count: 29, file_count: 43, ready: true }))
      .mockResolvedValueOnce(response(pending))
      .mockResolvedValueOnce(response(completed)));

    render(<AnalysisPage />);

    await user.click(await screen.findByRole("button", { name: /validasi dataset/i }));
    await user.click(await screen.findByRole("button", { name: /jalankan analisis/i }));

    expect(await screen.findByText(/tf-idf kelompok/i)).toBeInTheDocument();
    expect(await screen.findByText(/analisis selesai/i)).toBeInTheDocument();
  });

  it("shows chart and export downloads after completion", async () => {
    const user = userEvent.setup();
    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce(response([dataset]))
      .mockResolvedValueOnce(response({ dataset_id: "d1", dataset_name: "UTS A1", student_count: 29, file_count: 43, ready: true }))
      .mockResolvedValueOnce(response({
        id: "a3", dataset_id: "d1", dataset_name_snapshot: "UTS A1", status: "completed", progress: 100,
        current_stage: "Selesai", file_count_snapshot: 43, student_count_snapshot: 29, result_path: "analyses/a3",
        created_at: "2026-01-05T08:00:00Z", started_at: "2026-01-05T08:00:01Z", completed_at: "2026-01-05T08:01:00Z",
      }))
      .mockResolvedValueOnce(response({ charts: ["similarity_distribution.png", "average_similarity.png"] })));

    render(<AnalysisPage />);
    await user.click(await screen.findByRole("button", { name: /validasi dataset/i }));
    await user.click(await screen.findByRole("button", { name: /jalankan analisis/i }));

    expect(await screen.findByRole("link", { name: /csv ringkasan/i })).toHaveAttribute("href", "/api/analyses/a3/exports/summary.csv");
    expect(await screen.findByRole("img", { name: /similarity distribution/i })).toBeInTheDocument();
  });

  it("shows failed status as terminal", async () => {
    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce(response([dataset]))
      .mockResolvedValueOnce(response({ dataset_id: "d1", dataset_name: "UTS A1", student_count: 29, file_count: 43, ready: true }))
      .mockResolvedValueOnce(response({
        id: "a2", dataset_id: "d1", dataset_name_snapshot: "UTS A1", status: "failed", progress: 0,
        current_stage: "Gagal", file_count_snapshot: 43, student_count_snapshot: 29, result_path: null,
        created_at: "2026-01-05T08:00:00Z", started_at: null, completed_at: null,
      })));

    const user = userEvent.setup();
    render(<AnalysisPage />);
    await user.click(await screen.findByRole("button", { name: /validasi dataset/i }));
    await user.click(await screen.findByRole("button", { name: /jalankan analisis/i }));

    expect(await screen.findByText(/analisis gagal/i)).toBeInTheDocument();
  });
});
