from sqlalchemy.orm import Session
from app.db.base import Base
from app.db.session import engine
from app.models import *  # noqa: F401,F403
from app.services.seeding import seed_companies
from app.models.daily_digest import DailyDigest
from datetime import date


def init_db():
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        seed_companies(db)
        if not db.query(DailyDigest).first():
            db.add(DailyDigest(date=date.today(), content='# Daily Digest\n\nInitial digest generated at bootstrap.', sent=False))
            db.commit()


if __name__ == '__main__':
    init_db()
