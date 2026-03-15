# Competitor Pulse

Competitive intelligence dashboard for pharma/biotech teams. Tracks companies, news, SEC filings, clinical trials, and daily digests.

## Stack
- FastAPI + SQLAlchemy + PostgreSQL
- React + Vite + Tailwind CSS
- Docker Compose + nginx

## Local structure
- `backend/` FastAPI API, models, seed and ingestion scripts
- `frontend/` React dashboard UI
- `docs/plans/` design and implementation docs

## API
- `GET /api/health`
- `GET /api/companies`
- `POST /api/companies`
- `DELETE /api/companies/{id}`
- `GET /api/feed`
- `GET /api/feed/{company_id}`
- `GET /api/stats`
- `GET /api/digests`
- `GET /api/digests/{date}`

## Ingestion scripts
- `python -m app.init_db`
- `python scripts/fetch_news.py`
- `python scripts/fetch_sec.py`
- `python scripts/fetch_trials.py`

## Deployment notes
- Frontend exposed on port `3052`
- Docker network: external `dokploy-network`
- Backend Dockerfile sets `ENV PYTHONPATH=/app`
- nginx config sets `root /usr/share/nginx/html;`
