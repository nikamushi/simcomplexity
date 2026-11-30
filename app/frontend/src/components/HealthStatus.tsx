import { useHealth } from "../hooks/useHealth";

export function HealthStatus() {
  const health = useHealth();

  return (
    <div
      role="status"
      aria-label="Status backend"
      className={`health-status health-status--${health.phase}`}
    >
      {health.phase === "loading" && <p>Memeriksa backend...</p>}
      {health.phase === "ok" && (
        <>
          <p>Backend: {health.data.status}</p>
          <p>Database: {health.data.database}</p>
          <p className="health-status__version">Versi {health.data.version}</p>
        </>
      )}
      {health.phase === "error" && <p>Backend tidak tersambung</p>}
    </div>
  );
}
