import { describe, expect, it } from "vitest";

import config from "./vite.config";

describe("vite config", () => {
  it("proxies /api to the local FastAPI backend", () => {
    expect(config.server?.proxy?.["/api"]).toEqual({
      target: "http://127.0.0.1:8000",
      changeOrigin: true,
    });
  });
});
