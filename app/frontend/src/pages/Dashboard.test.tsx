import { afterEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";

import { DashboardPage } from "./DashboardPage";
import { AboutPage } from "./AboutPage";

function response(body: unknown, ok = true) {
  return { ok, status: ok ? 200 : 500, json: async () => body } as Response;
}

afterEach(() => vi.unstubAllGlobals());

describe("Dashboard and About", () => {
  it("shows dashboard empty state when no dataset exists", async () => {
    vi.stubGlobal("fetch", vi.fn(async (input: RequestInfo | URL) => {
      const url = String(input);
      if (url.endsWith("/datasets")) return response([]);
      if (url.endsWith("/analyses")) return response([]);
      if (url.endsWith("/backups")) return response([]);
      return response({});
    }));

    render(<MemoryRouter><DashboardPage /></MemoryRouter>);

    expect(await screen.findByText(/belum ada dataset/i)).toBeInTheDocument();
  });

  it("shows summary cards and history for available data", async () => {
    vi.stubGlobal("fetch", vi.fn(async (input: RequestInfo | URL) => {
      const url = String(input);
      if (url.endsWith("/datasets")) return response([{ id:"d1", name:"UTS", description:null, file_count:43, student_count:63, created_at:"2026-01-01T00:00:00Z", updated_at:"2026-01-01T00:00:00Z" }]);
      if (url.endsWith("/analyses")) return response([{ id:"a1", dataset_id:"d1", dataset_name_snapshot:"UTS", status:"completed", progress:100, current_stage:"Selesai", file_count_snapshot:43, student_count_snapshot:63, result_path:"analyses/a1", created_at:"2026-01-01T00:00:00Z", started_at:null, completed_at:"2026-01-01T00:01:00Z" }]);
      if (url.includes("/analyses/a1/summary")) return response({ summary:[{group:"A1_Q1", count:"406", minimum:"0", maximum:"1", average:"0.5", median:"0.4", standard_deviation:"0.1"}], metadata:{groups:{A1_Q1:{pairs:[{pair_id:"1__2", nim_left:"1", nim_right:"2", similarity:0.95}]}}}});
      if (url.endsWith("/backups")) return response([]);
      return response({});
    }));

    render(<MemoryRouter><DashboardPage /></MemoryRouter>);

    expect(await screen.findByText("Statistik similarity")).toBeInTheDocument();
    expect(screen.getAllByText("A1_Q1").length).toBeGreaterThan(0);
    expect(screen.getByText("Riwayat terbaru")).toBeInTheDocument();
  });

  it("creates and lists backup controls", async () => {
    const backup = { id:"b1", filename:"backup.zip", created_at:"2026-01-01T00:00:00Z", size_bytes:1024 };
    vi.stubGlobal("fetch", vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
      const url = String(input);
      if (url.endsWith("/datasets")) return response([{ id:"d1", name:"UTS", description:null, file_count:43, student_count:63, created_at:"2026-01-01T00:00:00Z", updated_at:"2026-01-01T00:00:00Z" }]);
      if (url.endsWith("/analyses")) return response([]);
      if (url.endsWith("/backups") && init?.method === "POST") return response(backup);
      if (url.endsWith("/backups")) return response([]);
      return response({});
    }));

    const user = userEvent.setup();
    render(<MemoryRouter><DashboardPage /></MemoryRouter>);

    expect(await screen.findByRole("heading", { name:"Backup dan restore" })).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name:"Buat backup" }));

    expect(await screen.findByText("backup.zip")).toBeInTheDocument();
  });

  it("confirms deleting an analysis history record", async () => {
    const history = { id:"a1", dataset_id:"d1", dataset_name_snapshot:"UTS", status:"completed", progress:100, current_stage:"Selesai", file_count_snapshot:43, student_count_snapshot:63, result_path:"analyses/a1", created_at:"2026-01-01T00:00:00Z", started_at:null, completed_at:"2026-01-01T00:01:00Z" };
    vi.stubGlobal("fetch", vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
      const url = String(input);
      if (url.endsWith("/datasets")) return response([{ id:"d1", name:"UTS", description:null, file_count:43, student_count:63, created_at:"2026-01-01T00:00:00Z", updated_at:"2026-01-01T00:00:00Z" }]);
      if (url.endsWith("/analyses/a1") && init?.method === "DELETE") return response(null, true);
      if (url.endsWith("/analyses") ) return response([history]);
      if (url.includes("/analyses/a1/summary")) return response({ summary:[], metadata:{groups:{}} });
      if (url.endsWith("/backups")) return response([]);
      return response({});
    }));

    const user = userEvent.setup();
    render(<MemoryRouter><DashboardPage /></MemoryRouter>);

    await user.click(await screen.findByRole("button", { name:"Hapus" }));
    const dialog = screen.getByRole("dialog", { name:/konfirmasi hapus riwayat/i });
    await user.click(within(dialog).getByRole("button", { name:"Hapus riwayat" }));

    expect(await screen.findByText(/riwayat dan folder hasil berhasil dihapus/i)).toBeInTheDocument();
  });

  it("shows research context and limitations", () => {
    render(<AboutPage />);

    expect(screen.getByText(/gambaran penelitian/i)).toBeInTheDocument();
    expect(screen.getByRole("heading", { name:/batasan interpretasi/i })).toBeInTheDocument();
    expect(screen.getByText(/bukan bukti plagiarisme/i)).toBeInTheDocument();
  });
});
