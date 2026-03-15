from sqlalchemy.orm import Session
from app.db.session import engine
from app.models.company import Company
from app.ingestion.sec import ingest_sec_for_company

CIK_MAP = {
    'ABBV': '1551152',
    'JNJ': '200406',
    'AZN': '901832',
    'PFE': '78003',
    'LLY': '59478',
    'NVS': '1114446',
    'BGNE': '1651308',
}

with Session(engine) as db:
    for company in db.query(Company).filter(Company.is_tracked.is_(True)).all():
        ingest_sec_for_company(db, company, CIK_MAP.get(company.ticker))
