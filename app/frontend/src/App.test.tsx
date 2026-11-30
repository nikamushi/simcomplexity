import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";

import App from "./App";

const healthyBackend = {
  status: "ok",
  database: "ok",
  version: "0.1.0",
};

function renderApp(initialPath = "/") {
  return render(
    <MemoryRouter initialEntries={[initialPath]}>
      <App />
    </MemoryRouter>,
  );
}

beforeEach(() => {
  vi.stubGlobal(
    "fetch",
    vi.fn(async (input: RequestInfo | URL) => {
      const url = String(input);
      if (url.endsWith("/datasets")) {
        return {
          ok: true,
          status: 200,
          json: async () => [],
        };
      }
      return {
        ok: true,
        status: 200,
        json: async () => healthyBackend,
      };
    }),
  );
});

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("application shell", () => {
  it("offers five main navigation destinations", () => {
    renderApp();

    const navigation = screen.getByRole("navigation", {
      name: /navigasi utama/i,
    });
    const links = within(navigation).getAllByRole("link");

    expect(links).toHaveLength(5);
    expect(links.map((link) => link.textContent)).toEqual([
      "Dashboard",
      "Data Mahasiswa",
      "Analisis Similarity",
      "Perbandingan Jawaban",
      "Tentang Penelitian",
    ]);
  });

  it.each([
    ["/", "Dashboard"],
    ["/data-mahasiswa", "Data Mahasiswa"],
    ["/analisis-similarity", "Analisis Similarity"],
    ["/perbandingan-jawaban", "Perbandingan Jawaban"],
    ["/tentang-penelitian", "Tentang Penelitian"],
  ])("renders the %s placeholder page", (path, heading) => {
    renderApp(path);

    expect(
      screen.getByRole("heading", { level: 1, name: heading }),
    ).toBeInTheDocument();
  });

  it("navigates between placeholder pages", async () => {
    const user = userEvent.setup();
    renderApp();

    await user.click(screen.getByRole("link", { name: "Data Mahasiswa" }));

    expect(
      screen.getByRole("heading", { level: 1, name: "Data Mahasiswa" }),
    ).toBeInTheDocument();
  });

  it("shows the backend health result in the shell", async () => {
    renderApp();

    const status = await screen.findByRole("status", {
      name: /status backend/i,
    });

    expect(status).toHaveTextContent(/backend: ok/i);
    expect(status).toHaveTextContent(/database: ok/i);
  });

  it("offers a mobile menu toggle and skip link", async () => {
    const user = userEvent.setup();
    renderApp();

    expect(screen.getByRole("link", { name: /lewati ke konten/i })).toBeInTheDocument();
    const menu = screen.getByRole("button", { name: "Menu" });
    await user.click(menu);
    expect(screen.getByRole("button", { name: "Tutup menu" })).toHaveAttribute("aria-expanded", "true");
  });

  it("shows a clear message when the backend is unreachable", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("offline")));

    renderApp();

    const status = await screen.findByRole("status", {
      name: /status backend/i,
    });

    expect(status).toHaveTextContent(/tidak tersambung/i);
  });
});
