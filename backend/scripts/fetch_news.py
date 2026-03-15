from sqlalchemy.orm import Session
from app.db.session import engine
from app.models.company import Company
from app.ingestion.news import ingest_news_for_company

with Session(engine) as db:
    for company in db.query(Company).filter(Company.is_tracked.is_(True)).all():
        ingest_news_for_company(db, company)
