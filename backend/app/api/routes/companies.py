from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyRead

router = APIRouter(prefix='/api/companies', tags=['companies'])


@router.get('', response_model=list[CompanyRead])
def list_companies(db: Session = Depends(get_db)):
    return db.query(Company).filter(Company.is_tracked.is_(True)).order_by(Company.name).all()


@router.post('', response_model=CompanyRead)
def add_company(payload: CompanyCreate, db: Session = Depends(get_db)):
    existing = db.query(Company).filter(Company.ticker == payload.ticker.upper()).first()
    if existing:
        existing.is_tracked = True
        db.commit()
        db.refresh(existing)
        return existing
    data = payload.model_dump()
    data['ticker'] = payload.ticker.upper()
    company = Company(**data, is_tracked=True)
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


@router.delete('/{company_id}')
def untrack_company(company_id: int, db: Session = Depends(get_db)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail='Company not found')
    company.is_tracked = False
    db.commit()
    return {'status': 'ok'}
