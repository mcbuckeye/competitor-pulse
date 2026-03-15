from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.health import router as health_router
from app.api.routes.companies import router as companies_router
from app.api.routes.digests import router as digests_router
from app.api.routes.feed import router as feed_router
from app.api.routes.stats import router as stats_router
from app.core.config import settings
from app.init_db import init_db

app = FastAPI(title=settings.app_name)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(',') if origin.strip()] or ['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(health_router)
app.include_router(companies_router)
app.include_router(digests_router)
app.include_router(feed_router)
app.include_router(stats_router)


@app.on_event('startup')
def startup_event():
    init_db()
