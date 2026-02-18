# OpenLake MVP

OpenLake MVP is a local-first ELT-oriented platform with FastAPI + Celery backend and Next.js frontend.

## Features
- JWT auth + RBAC (Admin, Data Geek, Analyst)
- Data catalog with dataset versions + readiness status
- Ingestion jobs (CSV/XLSX/JSON upload), job status logs
- MinIO raw/curated object layout (`raw/{dataset_id}/{version}` and `curated/{dataset_id}/{version}`)
- Basic data quality/analytics endpoints (descriptive, correlation, outliers, survey helper)
- Insights generator (deterministic template, optional LLM switch)
- Basic dashboard entities + admin user listing

## Repository structure
- `backend/` FastAPI API, SQLModel models, Celery worker, Alembic migration, tests, seed script
- `frontend/` Next.js + TypeScript + Tailwind UI
- `docker-compose.yml` all services

## Run
1. Copy env:
   ```bash
   cp .env.example .env
   ```
2. Start stack:
   ```bash
   docker compose up --build
   ```
3. Apply migration + seed:
   ```bash
   docker compose exec backend alembic upgrade head
   docker compose exec backend python seed.py
   ```
4. Access:
   - Frontend: http://localhost:3000
   - API docs: http://localhost:8000/docs
   - MinIO: http://localhost:9001

## Test credentials
- admin@openlake.local / admin123
- geek@openlake.local / geek123
- analyst@openlake.local / analyst123

## API highlights
- Auth: `POST /api/auth/login`, `GET /api/auth/me`
- Datasets: `POST /api/datasets`, `GET /api/datasets`
- Ingestion: `POST /api/jobs/upload`, `GET /api/jobs/{id}`, `GET /api/ingest/presigned`
- Analytics (>=3):
  - `GET /api/analytics/descriptive/{dataset_id}`
  - `GET /api/analytics/correlation/{dataset_id}`
  - `GET /api/analytics/outliers/{dataset_id}`
  - `GET /api/analytics/survey/{dataset_id}`
- Insights (>=2):
  - `POST /api/insights/generate`
  - `GET /api/insights/template/{dataset_id}`

## Notes
- Postgres connector and media/LiDAR connectors are scaffold-ready at the model/job layer; Phase-0 currently emphasizes file-based ingestion path.
- LLM defaults to `LLM_PROVIDER=none` and never requires paid APIs.
