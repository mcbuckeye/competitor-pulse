from sqlalchemy.orm import Session
from app.data.seed_companies import SEED_COMPANIES
from app.models.company import Company


def seed_companies(db: Session) -> None:
    for payload in SEED_COMPANIES:
        existing = db.query(Company).filter(Company.ticker == payload['ticker']).first()
        if existing:
            existing.is_tracked = True
            continue
        db.add(Company(**payload, description=f"Tracked competitor: {payload['name']}"))
    db.commit()
