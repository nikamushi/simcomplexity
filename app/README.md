# SimComplexity app

Local-only React + Vite frontend, FastAPI backend, SQLite metadata, and filesystem storage.
The research notebooks and `notebooks/hasil_*` artifacts are never modified by this app.

## Layout

```text
app/
├── frontend/          React + TypeScript + Vite shell
├── backend/
│   ├── app/           FastAPI application (api, core, models, schemas, ...)
│   ├── migrations/    Alembic migrations
│   ├── tests/         pytest suite
│   └── requirements.txt
└── storage/           analyses/, backups/, temp/ (runtime data, ignored by Git)
```

## Setup

From the repository root:

```bash
cp .env.example .env

# Backend
cd app/backend
python -m venv .venv
.venv/Scripts/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Frontend (second terminal)
cd app/frontend
npm install
npm run dev
```

Vite serves the UI on `http://localhost:5173` and proxies `/api` to
`http://127.0.0.1:8000`. The backend binds loopback by default; there is no auth.

## Checks

```bash
cd app/backend && .venv/Scripts/python -m pytest
cd app/frontend && npm test && npm run typecheck && npm run build
```

`GET /api/health` returns the backend and database status, which the shell displays.
