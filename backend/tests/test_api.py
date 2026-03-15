from datetime import date, datetime, timezone
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models.company import Company
from app.models.news_item import NewsItem
from app.models.sec_filing import SECFiling
from app.models.clinical_trial import ClinicalTrial
from app.models.daily_digest import DailyDigest


engine = create_engine('sqlite://', connect_args={'check_same_thread': False}, poolclass=StaticPool)
TestingSessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    company = Company(name='Pfizer', ticker='PFE', sector='Pharma', description='desc', website='https://pfizer.com', is_tracked=True)
    db.add(company)
    db.commit()
    db.refresh(company)
    db.add(NewsItem(company_id=company.id, title='Pfizer update', source='Google News', url='https://example.com/news', published_at=datetime.now(timezone.utc), summary='summary', sentiment='positive', relevance_score=0.9))
    db.add(SECFiling(company_id=company.id, filing_type='8-K', filed_at=date.today(), url='https://example.com/sec', description='filing'))
    db.add(ClinicalTrial(company_id=company.id, trial_id='NCT123', title='Trial', phase='Phase 3', status='Recruiting', condition='Cancer', last_updated=date.today(), url='https://example.com/trial'))
    db.add(DailyDigest(date=date.today(), content='digest', sent=False))
    db.commit()
    db.close()


def test_companies_and_feed_endpoints():
    reset_db()
    companies = client.get('/api/companies')
    assert companies.status_code == 200
    assert companies.json()[0]['ticker'] == 'PFE'

    feed = client.get('/api/feed')
    assert feed.status_code == 200
    assert len(feed.json()) == 3

    stats = client.get('/api/stats')
    assert stats.status_code == 200
    assert stats.json()['companies_tracked'] == 1

    digests = client.get('/api/digests')
    assert digests.status_code == 200
    assert len(digests.json()) == 1


def test_add_and_untrack_company():
    reset_db()
    response = client.post('/api/companies', json={'name': 'AbbVie', 'ticker': 'ABBV', 'sector': 'Pharma', 'description': 'desc', 'website': 'https://abbvie.com'})
    assert response.status_code == 200
    company_id = response.json()['id']
    deleted = client.delete(f'/api/companies/{company_id}')
    assert deleted.status_code == 200
