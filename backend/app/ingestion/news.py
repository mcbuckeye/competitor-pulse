from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import feedparser
from sqlalchemy.orm import Session
from app.models.news_item import NewsItem


def _parse_date(value: str | None) -> datetime:
    if not value:
        return datetime.now(timezone.utc)
    return parsedate_to_datetime(value).astimezone(timezone.utc)


def fetch_company_news(company_name: str, ticker: str):
    query = f'https://news.google.com/rss/search?q={company_name}%20{ticker}%20pharma&hl=en-US&gl=US&ceid=US:en'
    return feedparser.parse(query)


def ingest_news_for_company(db: Session, company):
    parsed = fetch_company_news(company.name, company.ticker)
    created = 0
    for entry in parsed.entries[:10]:
        url = entry.get('link')
        exists = db.query(NewsItem).filter(NewsItem.company_id == company.id, NewsItem.url == url).first()
        if exists:
            continue
        title = entry.get('title', '')
        db.add(NewsItem(
            company_id=company.id,
            title=title,
            source=getattr(entry, 'source', {}).get('title', 'Google News') if hasattr(entry, 'source') else 'Google News',
            url=url,
            published_at=_parse_date(entry.get('published')),
            summary=entry.get('summary'),
            sentiment='neutral',
            relevance_score=0.9 if company.ticker.lower() in title.lower() or company.name.lower() in title.lower() else 0.6,
        ))
        created += 1
    db.commit()
    return created
