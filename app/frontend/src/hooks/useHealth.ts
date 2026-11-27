import { useEffect, useState } from "react";

import { fetchHealth } from "../services/health";
import type { HealthResponse } from "../types/health";

type HealthState =
  | { phase: "loading"; data: null }
  | { phase: "ok"; data: HealthResponse }
  | { phase: "error"; data: null };

export function useHealth(): HealthState {
  const [state, setState] = useState<HealthState>({ phase: "loading", data: null });

  useEffect(() => {
    let cancelled = false;

    fetchHealth()
      .then((data) => {
        if (!cancelled) {
          setState({ phase: "ok", data });
        }
      })
      .catch(() => {
        if (!cancelled) {
          setState({ phase: "error", data: null });
        }
      });

    return () => {
      cancelled = true;
    };
  }, []);

  return state;
}
