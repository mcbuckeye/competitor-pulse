from datetime import datetime, time, timezone
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.company import Company
from app.models.news_item import NewsItem
from app.models.sec_filing import SECFiling
from app.models.clinical_trial import ClinicalTrial
from app.schemas.company import CompanyRead
from app.schemas.feed import FeedItem

router = APIRouter(prefix='/api', tags=['feed'])


def serialize_company(company: Company):
    return CompanyRead.model_validate(company)


@router.get('/feed', response_model=list[FeedItem])
def unified_feed(
    company_id: int | None = None,
    item_type: str | None = Query(default=None),
    sentiment: str | None = None,
    db: Session = Depends(get_db),
):
    return _build_feed(db, company_id, item_type, sentiment)


@router.get('/feed/{company_id}', response_model=list[FeedItem])
def company_feed(company_id: int, db: Session = Depends(get_db)):
    return _build_feed(db, company_id, None, None)


def _build_feed(db: Session, company_id: int | None, item_type: str | None, sentiment: str | None):
    items = []
    company_filter = [Company.id == company_id] if company_id else []
    companies = {c.id: c for c in db.query(Company).all()}
    if item_type in (None, 'news'):
        query = db.query(NewsItem)
        if company_id:
            query = query.filter(NewsItem.company_id == company_id)
        if sentiment:
            query = query.filter(NewsItem.sentiment == sentiment)
        for item in query.all():
            items.append(FeedItem(item_type='news', item_date=item.published_at, company=serialize_company(companies[item.company_id]), payload={
                'id': item.id, 'title': item.title, 'source': item.source, 'url': item.url, 'summary': item.summary, 'sentiment': item.sentiment, 'relevance_score': item.relevance_score,
            }))
    if item_type in (None, 'sec'):
        query = db.query(SECFiling)
        if company_id:
            query = query.filter(SECFiling.company_id == company_id)
        for item in query.all():
            items.append(FeedItem(item_type='sec', item_date=datetime.combine(item.filed_at, time.min, tzinfo=timezone.utc), company=serialize_company(companies[item.company_id]), payload={
                'id': item.id, 'filing_type': item.filing_type, 'url': item.url, 'description': item.description,
            }))
    if item_type in (None, 'trial'):
        query = db.query(ClinicalTrial)
        if company_id:
            query = query.filter(ClinicalTrial.company_id == company_id)
        for item in query.all():
            when = datetime.combine(item.last_updated, time.min, tzinfo=timezone.utc) if item.last_updated else item.created_at
            items.append(FeedItem(item_type='trial', item_date=when, company=serialize_company(companies[item.company_id]), payload={
                'id': item.id, 'trial_id': item.trial_id, 'title': item.title, 'phase': item.phase, 'status': item.status, 'condition': item.condition, 'url': item.url,
            }))
    def _sort_value(item: FeedItem):
        value = item.item_date
        if isinstance(value, datetime):
            return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value.astimezone(timezone.utc)
        return datetime.combine(value, time.min, tzinfo=timezone.utc)

    items.sort(key=_sort_value, reverse=True)
    return items
