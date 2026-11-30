import { useCallback, useEffect, useState } from "react";

import {
  createDataset,
  deleteDataset,
  fetchDatasets,
} from "../services/datasets";
import type { Dataset, DatasetInput } from "../types/dataset";

export type DatasetsState =
  | { phase: "loading"; items: Dataset[] }
  | { phase: "error"; items: Dataset[]; message: string }
  | { phase: "ready"; items: Dataset[] };

export function useDatasets() {
  const [state, setState] = useState<DatasetsState>({
    phase: "loading",
    items: [],
  });

  const load = useCallback(() => {
    setState((current) => ({ phase: "loading", items: current.items }));

    return fetchDatasets()
      .then((items) => setState({ phase: "ready", items }))
      .catch((error: unknown) =>
        setState({
          phase: "error",
          items: [],
          message:
            error instanceof Error
              ? error.message
              : "Gagal memuat dataset.",
        }),
      );
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const create = useCallback(async (payload: DatasetInput) => {
    const dataset = await createDataset(payload);
    setState((current) => ({
      phase: "ready",
      items: [dataset, ...current.items],
    }));
    return dataset;
  }, []);

  const remove = useCallback(async (datasetId: string) => {
    await deleteDataset(datasetId);
    setState((current) => ({
      phase: "ready",
      items: current.items.filter((item) => item.id !== datasetId),
    }));
  }, []);

  return { state, reload: load, create, remove };
}
