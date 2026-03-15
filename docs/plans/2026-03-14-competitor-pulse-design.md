# Competitor Pulse Dashboard — Design

## Goal
Build a production-ready competitive intelligence dashboard for pharma/biotech leadership that aggregates company-specific news, SEC filings, and clinical trial updates into a unified feed with fast filtering, company drill-downs, and daily digest support.

## Recommended Approach

### Option A — Monolith FastAPI + React + PostgreSQL with standalone ingestion scripts (**recommended**)
- FastAPI serves the API and owns SQLAlchemy models and ingestion utilities.
- React/Vite frontend consumes the API through nginx.
- PostgreSQL stores normalized company, news, filing, trial, and digest data.
- Standalone Python scripts fetch from Google News RSS, SEC EDGAR feeds/search, and ClinicalTrials.gov.
- Best fit because it is simple to deploy via Docker Compose, matches the required stack, and keeps ingestion reusable for launchd.

### Option B — Add background workers/queue
- Introduce Redis + worker for ingestion and digest generation.
- Better for scale and scheduling complexity, but adds operational overhead and is unnecessary for the requested launch scope.

### Option C — Frontend-server rendering + backend proxy
- Could reduce client logic, but complicates deployment and weakens the clean API boundary needed for future automation and integrations.

## Architecture
- **Backend:** FastAPI, SQLAlchemy ORM, Pydantic schemas, Alembic migrations, PostgreSQL.
- **Frontend:** React, Vite, TypeScript, React Router, Tailwind CSS, dark responsive layout.
- **Infra:** Docker Compose with `competitorpulse-*` service names, backend on internal port 8000, frontend exposed on host port 3052 via nginx.
- **Data ingestion:** `scripts/fetch_news.py`, `scripts/fetch_sec.py`, `scripts/fetch_trials.py`, plus a shared DB/session layer. Scripts upsert by stable external identifiers and mark new rows.

## Data Model
- `Company`: tracked company metadata and canonical ticker.
- `NewsItem`: article metadata with source, sentiment, relevance score, summary, and publication time.
- `SECFiling`: filing type, filing date, description, URL.
- `ClinicalTrial`: trial identifier, title, phase, status, condition, updated time, URL.
- `DailyDigest`: markdown digest content by date with generated/sent flags.

## Unified Feed Design
API feed items will be normalized into a single response envelope with:
- `item_type`: `news` | `sec` | `trial`
- `item_date`: canonical sortable timestamp/date
- embedded company summary
- type-specific payload fields

Filtering will support:
- company id
- item type
- sentiment (news only)
- date range
- sort order by newest/oldest

## Seed Strategy
- Preload the eight requested pharma companies.
- During seed/bootstrap, fetch recent real items from the free sources for each tracked company.
- Keep ingestion idempotent so rerunning seed/import is safe.

## Error Handling
- External fetchers should fail independently and log cleanly without corrupting data.
- Duplicate detection must be based on stable URLs/IDs plus company relationships.
- API returns consistent JSON errors and health information.
- Frontend should show empty states and loading/error states instead of blank screens.

## Testing Strategy
- Backend pytest coverage for models, API endpoints, filters, and ingestion parsing utilities.
- Frontend build validation plus component/page tests where practical.
- Playwright E2E to verify dashboard load, filtering, company detail navigation, and add-company flow.
- Deployment verification against the live URL, including all required API endpoints.

## Deployment Notes
- Backend Dockerfile must include `ENV PYTHONPATH=/app`.
- nginx config must include `root /usr/share/nginx/html;` and SPA fallback.
- `docker-compose.yml` must expose `3052:80` and use external `dokploy-network`.
- Deploy via `~/shared/scripts/dokploy-setup.sh competitor-pulse "Competitor Pulse Dashboard"`.
- Cloudflare tunnel route must target `competitor-pulse.machomelab.com` → `http://127.0.0.1:3052`.

## Implementation Sections
1. Scaffold backend, models, migrations, seed/ingestion foundations.
2. Build API endpoints and backend tests.
3. Build React dashboard, company detail page, add-company form, filtering UI.
4. Add Docker/nginx/deploy config.
5. Seed with live data, run verification, push, deploy, and test live endpoints.
