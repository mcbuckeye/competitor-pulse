from datetime import date, datetime, time, timedelta, timezone
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.company import Company
from app.models.news_item import NewsItem
from app.models.sec_filing import SECFiling
from app.models.clinical_trial import ClinicalTrial
from app.schemas.feed import StatsResponse

router = APIRouter(prefix='/api', tags=['stats'])


@router.get('/stats', response_model=StatsResponse)
def stats(db: Session = Depends(get_db)):
    today = date.today()
    week_ago = today - timedelta(days=7)
    news = db.query(NewsItem).all()
    filings = db.query(SECFiling).all()
    trials = db.query(ClinicalTrial).all()
    all_dates = [item.published_at.replace(tzinfo=timezone.utc) if item.published_at.tzinfo is None else item.published_at.astimezone(timezone.utc) for item in news] + [datetime.combine(item.filed_at, time.min, tzinfo=timezone.utc) for item in filings] + [datetime.combine(item.last_updated, time.min, tzinfo=timezone.utc) for item in trials if item.last_updated]
    items_today = sum(1 for item in news if item.published_at.date() == today)
    items_today += sum(1 for item in filings if item.filed_at == today)
    items_today += sum(1 for item in trials if item.last_updated == today)
    items_this_week = sum(1 for item in news if item.published_at.date() >= week_ago)
    items_this_week += sum(1 for item in filings if item.filed_at >= week_ago)
    items_this_week += sum(1 for item in trials if item.last_updated and item.last_updated >= week_ago)
    return StatsResponse(
        companies_tracked=db.query(Company).filter(Company.is_tracked.is_(True)).count(),
        items_today=items_today,
        items_this_week=items_this_week,
        total_items=len(news) + len(filings) + len(trials),
        last_update=max(all_dates) if all_dates else None,
    )
