from datetime import date
import httpx
from sqlalchemy.orm import Session
from app.models.sec_filing import SECFiling

USER_AGENT = {'User-Agent': 'CompetitorPulse/1.0 admin@machomelab.com'}


def fetch_sec_submissions(cik: str):
    url = f'https://data.sec.gov/submissions/CIK{cik.zfill(10)}.json'
    with httpx.Client(timeout=20, headers=USER_AGENT) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.json()


def ingest_sec_for_company(db: Session, company, cik: str | None = None):
    if not cik:
        return 0
    data = fetch_sec_submissions(cik)
    recent = data.get('filings', {}).get('recent', {})
    created = 0
    for idx, accession in enumerate(recent.get('accessionNumber', [])[:10]):
        filing_type = recent.get('form', [])[idx]
        filed = date.fromisoformat(recent.get('filingDate', [])[idx])
        accession_nodash = accession.replace('-', '')
        primary_doc = recent.get('primaryDocument', [])[idx]
        url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession_nodash}/{primary_doc}"
        exists = db.query(SECFiling).filter(SECFiling.company_id == company.id, SECFiling.url == url).first()
        if exists:
            continue
        db.add(SECFiling(company_id=company.id, filing_type=filing_type, filed_at=filed, url=url, description=f'{company.name} {filing_type} filing'))
        created += 1
    db.commit()
    return created
