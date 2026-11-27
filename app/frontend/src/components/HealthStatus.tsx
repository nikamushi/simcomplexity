import { useHealth } from "../hooks/useHealth";

export function HealthStatus() {
  const health = useHealth();

  return (
    <div
      role="status"
      aria-label="Status backend"
      className={`health-status health-status--${health.phase}`}
    >
      {health.phase === "loading" && "Memeriksa backend..."}
      {health.phase === "ok" &&
        `Backend ${health.data.status} · Database ${health.data.database} · v${health.data.version}`}
      {health.phase === "error" && "Backend tidak tersambung"}
    </div>
  );
}
