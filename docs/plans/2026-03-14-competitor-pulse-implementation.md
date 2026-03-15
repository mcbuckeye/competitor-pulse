# Competitor Pulse Dashboard Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build and deploy a full-stack pharma/biotech competitive intelligence dashboard with FastAPI, PostgreSQL, React/Vite, real-data ingestion scripts, and live Dokploy deployment.

**Architecture:** A FastAPI backend exposes normalized company, feed, digest, stats, and health endpoints backed by PostgreSQL via SQLAlchemy and Alembic. A React/Vite/Tailwind frontend served by nginx on port 3052 consumes the API and provides dashboard, filters, company detail views, and add-company flow. Standalone Python ingestion scripts fetch Google News RSS, EDGAR data, and ClinicalTrials.gov updates into the database using idempotent upserts.

**Tech Stack:** FastAPI, SQLAlchemy, Alembic, PostgreSQL, pytest, React, Vite, TypeScript, Tailwind CSS, React Router, nginx, Docker Compose, Playwright.

---

### Task 1: Scaffold project structure and baseline config

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/app/__init__.py`
- Create: `backend/app/main.py`
- Create: `backend/app/core/config.py`
- Create: `backend/app/db/base.py`
- Create: `backend/app/db/session.py`
- Create: `backend/app/api/__init__.py`
- Create: `frontend/package.json`
- Create: `frontend/src/main.tsx`
- Create: `frontend/src/App.tsx`
- Create: `docker-compose.yml`
- Create: `backend/Dockerfile`
- Create: `frontend/Dockerfile`
- Create: `frontend/nginx.conf`
- Test: `backend/tests/test_health.py`

**Step 1: Write the failing test**
- Add a backend health test that imports the FastAPI app and expects `/api/health` to exist.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_health.py -v`
Expected: FAIL because app/config is not implemented.

**Step 3: Write minimal implementation**
- Create backend app factory and minimal `/api/health` route.
- Create frontend Vite/Tailwind scaffold placeholders.
- Add Dockerfiles and compose skeleton with prefixed service names and `3052:80`.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_health.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add .
git commit -m "chore: scaffold competitor pulse app"
```

### Task 2: Model the database and migration layer

**Files:**
- Create: `backend/app/models/company.py`
- Create: `backend/app/models/news_item.py`
- Create: `backend/app/models/sec_filing.py`
- Create: `backend/app/models/clinical_trial.py`
- Create: `backend/app/models/daily_digest.py`
- Create: `backend/app/models/__init__.py`
- Create: `backend/app/schemas/company.py`
- Create: `backend/app/schemas/feed.py`
- Create: `backend/alembic.ini`
- Create: `backend/alembic/env.py`
- Create: `backend/alembic/versions/0001_initial_schema.py`
- Test: `backend/tests/test_models.py`

**Step 1: Write the failing test**
- Add model tests asserting table metadata, required columns, and enum/value expectations.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_models.py -v`
Expected: FAIL because models do not exist.

**Step 3: Write minimal implementation**
- Add SQLAlchemy models, relationships, timestamps, and migration setup.
- Ensure the initial migration creates all required tables and indexes.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_models.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app backend/alembic backend/tests
git commit -m "feat: add database models and migration"
```

### Task 3: Seed tracked pharma companies

**Files:**
- Create: `backend/app/services/seeding.py`
- Create: `backend/app/data/seed_companies.py`
- Modify: `backend/app/main.py`
- Test: `backend/tests/test_seed_companies.py`

**Step 1: Write the failing test**
- Add a test expecting the eight required companies to be produced with correct tickers.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_seed_companies.py -v`
Expected: FAIL because seeding utilities do not exist.

**Step 3: Write minimal implementation**
- Add deterministic company seed definitions and startup/CLI seed hook.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_seed_companies.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app backend/tests
git commit -m "feat: add seed company definitions"
```

### Task 4: Build ingestion utilities for Google News RSS

**Files:**
- Create: `backend/app/ingestion/news.py`
- Create: `backend/scripts/fetch_news.py`
- Test: `backend/tests/test_news_ingestion.py`

**Step 1: Write the failing test**
- Add parser tests for RSS item normalization, duplicate handling, sentiment defaulting, and relevance score calculation.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_news_ingestion.py -v`
Expected: FAIL because the ingestion module does not exist.

**Step 3: Write minimal implementation**
- Parse Google News RSS for company/ticker queries.
- Normalize fields, infer neutral sentiment by default, and upsert on company+URL.
- Expose a standalone script entrypoint.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_news_ingestion.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app/ingestion backend/scripts backend/tests
git commit -m "feat: add news ingestion pipeline"
```

### Task 5: Build SEC ingestion utilities

**Files:**
- Create: `backend/app/ingestion/sec.py`
- Create: `backend/scripts/fetch_sec.py`
- Test: `backend/tests/test_sec_ingestion.py`

**Step 1: Write the failing test**
- Add tests for parsing EDGAR/submissions data into filing rows and deduping by company+url or accession metadata.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_sec_ingestion.py -v`
Expected: FAIL because SEC ingestion does not exist.

**Step 3: Write minimal implementation**
- Fetch recent company submissions/feed data, normalize filing type/date/description, and upsert filings.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_sec_ingestion.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app/ingestion/sec.py backend/scripts/fetch_sec.py backend/tests
git commit -m "feat: add sec ingestion pipeline"
```

### Task 6: Build ClinicalTrials.gov ingestion utilities

**Files:**
- Create: `backend/app/ingestion/trials.py`
- Create: `backend/scripts/fetch_trials.py`
- Test: `backend/tests/test_trials_ingestion.py`

**Step 1: Write the failing test**
- Add tests for parsing the API response into `ClinicalTrial` rows with stable NCT identifiers.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_trials_ingestion.py -v`
Expected: FAIL because trial ingestion does not exist.

**Step 3: Write minimal implementation**
- Query ClinicalTrials.gov for sponsor/company matches, normalize fields, and upsert by company+trial_id.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_trials_ingestion.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app/ingestion/trials.py backend/scripts/fetch_trials.py backend/tests
git commit -m "feat: add clinical trials ingestion pipeline"
```

### Task 7: Implement companies and digest API endpoints

**Files:**
- Create: `backend/app/api/routes/companies.py`
- Create: `backend/app/api/routes/digests.py`
- Create: `backend/app/schemas/digest.py`
- Modify: `backend/app/main.py`
- Test: `backend/tests/test_companies_api.py`
- Test: `backend/tests/test_digests_api.py`

**Step 1: Write the failing test**
- Add tests for listing companies, adding a company, soft-untracking a company, listing digests, and looking up a digest by date.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_companies_api.py backend/tests/test_digests_api.py -v`
Expected: FAIL because routes are not implemented.

**Step 3: Write minimal implementation**
- Add CRUD-style company endpoints and digest read endpoints.
- Keep DELETE as a tracked-flag update rather than row deletion.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_companies_api.py backend/tests/test_digests_api.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app/api backend/app/schemas backend/tests
 git commit -m "feat: add company and digest api endpoints"
```

### Task 8: Implement unified feed and stats endpoints

**Files:**
- Create: `backend/app/api/routes/feed.py`
- Create: `backend/app/api/routes/stats.py`
- Modify: `backend/app/schemas/feed.py`
- Test: `backend/tests/test_feed_api.py`
- Test: `backend/tests/test_stats_api.py`

**Step 1: Write the failing test**
- Add tests for mixed-type feed ordering, feed filters, company-specific feed, and summary stats.

**Step 2: Run test to verify it fails**
Run: `pytest backend/tests/test_feed_api.py backend/tests/test_stats_api.py -v`
Expected: FAIL because feed/stats routes do not exist.

**Step 3: Write minimal implementation**
- Build normalized feed query/serialization across news, filings, and trials.
- Implement summary counts and last update timestamp.

**Step 4: Run test to verify it passes**
Run: `pytest backend/tests/test_feed_api.py backend/tests/test_stats_api.py -v`
Expected: PASS

**Step 5: Commit**
```bash
git add backend/app backend/tests
 git commit -m "feat: add feed and stats endpoints"
```

### Task 9: Build frontend app shell and API client

**Files:**
- Create: `frontend/src/lib/api.ts`
- Create: `frontend/src/types.ts`
- Create: `frontend/src/layout/AppShell.tsx`
- Create: `frontend/src/components/SummaryCards.tsx`
- Create: `frontend/src/components/FilterBar.tsx`
- Create: `frontend/src/components/FeedList.tsx`
- Create: `frontend/src/pages/DashboardPage.tsx`
- Create: `frontend/src/pages/CompanyPage.tsx`
- Create: `frontend/src/pages/NotFoundPage.tsx`
- Test: `frontend/src/components/__tests__/SummaryCards.test.tsx`

**Step 1: Write the failing test**
- Add a simple component test for summary card rendering and basic formatting.

**Step 2: Run test to verify it fails**
Run: `npm test -- SummaryCards.test.tsx`
Expected: FAIL because frontend components do not exist.

**Step 3: Write minimal implementation**
- Configure routing, shared app shell, API client, and typed DTOs.
- Implement dark responsive layout foundations.

**Step 4: Run test to verify it passes**
Run: `npm test -- SummaryCards.test.tsx`
Expected: PASS

**Step 5: Commit**
```bash
git add frontend
 git commit -m "feat: add frontend shell and shared components"
```

### Task 10: Build dashboard, company detail, and add-company flow

**Files:**
- Create: `frontend/src/components/AddCompanyForm.tsx`
- Modify: `frontend/src/pages/DashboardPage.tsx`
- Modify: `frontend/src/pages/CompanyPage.tsx`
- Test: `frontend/src/pages/__tests__/DashboardPage.test.tsx`
- Test: `frontend/src/pages/__tests__/CompanyPage.test.tsx`

**Step 1: Write the failing test**
- Add page tests covering dashboard feed rendering/filter state and company detail tabs/add-company submit flow.

**Step 2: Run test to verify it fails**
Run: `npm test -- DashboardPage.test.tsx CompanyPage.test.tsx`
Expected: FAIL because full page behavior is not implemented.

**Step 3: Write minimal implementation**
- Render dashboard cards, filter bar, activity feed, and add-company form.
- Render company detail tabs for news/SEC/trials.

**Step 4: Run test to verify it passes**
Run: `npm test -- DashboardPage.test.tsx CompanyPage.test.tsx`
Expected: PASS

**Step 5: Commit**
```bash
git add frontend
 git commit -m "feat: build dashboard and company detail workflows"
```

### Task 11: Add E2E and deployment configuration

**Files:**
- Create: `playwright.config.ts`
- Create: `e2e/dashboard.spec.ts`
- Modify: `frontend/nginx.conf`
- Modify: `docker-compose.yml`
- Modify: `backend/Dockerfile`
- Modify: `frontend/Dockerfile`
- Test: `e2e/dashboard.spec.ts`

**Step 1: Write the failing test**
- Add a Playwright spec that expects the dashboard to load, filters to exist, and company detail navigation to work.

**Step 2: Run test to verify it fails**
Run: `npx playwright test e2e/dashboard.spec.ts`
Expected: FAIL because app/deploy config is incomplete.

**Step 3: Write minimal implementation**
- Finalize nginx root/SPA fallback, backend Dockerfile `ENV PYTHONPATH=/app`, healthchecks, compose ports, named volumes, and Dokploy-compatible network config.

**Step 4: Run test to verify it passes**
Run: `npx playwright test e2e/dashboard.spec.ts`
Expected: PASS

**Step 5: Commit**
```bash
git add .
 git commit -m "chore: finalize deployment and e2e coverage"
```

### Task 12: Seed real data, verify, deploy, and validate live endpoints

**Files:**
- Modify: `README.md`
- Modify: deployment/setup docs as needed
- Test: live endpoints and deployment commands log

**Step 1: Write the verification checklist**
- Document exact commands for running seed/import scripts, preflight, dokploy setup, push, and live curl checks.

**Step 2: Run verification locally/build-time**
Run:
- `~/shared/scripts/preflight.sh /Users/kayleighbot/supercoder/Projects/competitor-pulse`
- Seed/import commands for news, SEC, and trials
Expected: PASS or actionable fixes.

**Step 3: Deploy**
Run:
- `~/shared/scripts/dokploy-setup.sh competitor-pulse "Competitor Pulse Dashboard"`
- `git push origin main`
- wait 90 seconds

**Step 4: Verify live app and APIs**
Run:
- `curl -I https://competitor-pulse.machomelab.com`
- `curl https://competitor-pulse.machomelab.com/api/health`
- `curl https://competitor-pulse.machomelab.com/api/companies`
- `curl https://competitor-pulse.machomelab.com/api/feed`
- `curl https://competitor-pulse.machomelab.com/api/stats`
- `curl https://competitor-pulse.machomelab.com/api/digests`
Expected: HTTP 200 and valid JSON payloads.

**Step 5: Commit/report**
```bash
git add README.md docs
 git commit -m "docs: add deployment and verification notes"
```
- Notify Steve with GitHub URL, live URL, and verification summary.
