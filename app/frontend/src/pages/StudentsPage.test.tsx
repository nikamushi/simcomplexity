import { afterEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";

import { StudentsPage } from "./StudentsPage";
import type { Dataset } from "../types/dataset";

const dataset: Dataset = {
  id: "d1",
  name: "UTS A1",
  description: "Kelas A1",
  file_count: 43,
  student_count: 29,
  created_at: "2026-01-05T08:00:00Z",
  updated_at: "2026-01-05T08:00:00Z",
};

function jsonResponse(body: unknown, status = 200) {
  return {
    ok: status < 400,
    status,
    json: async () => body,
  } as Response;
}

function renderPage() {
  return render(
    <MemoryRouter>
      <StudentsPage />
    </MemoryRouter>,
  );
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("Data Mahasiswa page", () => {
  it("shows the empty state when no dataset exists", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(jsonResponse([])));

    renderPage();

    expect(
      (await screen.findAllByText(/belum ada dataset/i)).length,
    ).toBeGreaterThan(0);
    expect(
      screen.getByRole("button", { name: /tambah dataset/i }),
    ).toBeInTheDocument();
  });

  it("shows the dataset selector and summary", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(jsonResponse([dataset])));

    renderPage();

    const selector = await screen.findByLabelText(/dataset/i);
    expect(
      within(selector).getByRole("option", { name: "UTS A1" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: /ringkasan UTS A1/i }),
    ).toBeInTheDocument();
    expect(screen.getByText("43")).toBeInTheDocument();
    expect(screen.getByText("29")).toBeInTheDocument();
  });

  it("creates a dataset from the form", async () => {
    const user = userEvent.setup();
    const created = { ...dataset, id: "d2", name: "UAS A2" };
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(jsonResponse([]))
      .mockResolvedValueOnce(jsonResponse(created, 201));
    vi.stubGlobal("fetch", fetchMock);

    renderPage();

    await user.click(
      await screen.findByRole("button", { name: /tambah dataset/i }),
    );
    await user.type(screen.getByLabelText(/nama dataset/i), "UAS A2");
    await user.click(screen.getByRole("button", { name: /simpan dataset/i }));

    expect(
      await screen.findByRole("option", { name: "UAS A2" }),
    ).toBeInTheDocument();
    expect(fetchMock).toHaveBeenLastCalledWith(
      "/api/datasets",
      expect.objectContaining({ method: "POST" }),
    );
  });

  it("asks for confirmation before deleting and keeps the wording about history", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(jsonResponse([dataset]))
      .mockResolvedValueOnce(jsonResponse(null, 204));
    vi.stubGlobal("fetch", fetchMock);

    renderPage();

    await user.click(
      await screen.findByRole("button", { name: /hapus dataset/i }),
    );

    const dialog = screen.getByRole("dialog");
    expect(dialog).toHaveTextContent(/riwayat analisis.*tetap tersedia/i);
    expect(dialog).toHaveTextContent(/snapshot metadata/i);

    await user.click(
      within(dialog).getByRole("button", { name: /hapus dataset/i }),
    );

    expect(
      (await screen.findAllByText(/belum ada dataset/i)).length,
    ).toBeGreaterThan(0);
    expect(fetchMock).toHaveBeenLastCalledWith("/api/datasets/d1", {
      method: "DELETE",
    });
  });

  it("shows an error with a retry action when loading fails", async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(
        jsonResponse({ detail: "Database tidak tersedia." }, 500),
      )
      .mockResolvedValueOnce(jsonResponse([]));
    vi.stubGlobal("fetch", fetchMock);

    renderPage();

    expect(await screen.findByRole("alert")).toHaveTextContent(
      /database tidak tersedia/i,
    );

    await userEvent.setup().click(screen.getByRole("button", { name: /coba lagi/i }));

    expect(
      (await screen.findAllByText(/belum ada dataset/i)).length,
    ).toBeGreaterThan(0);
  });
});
