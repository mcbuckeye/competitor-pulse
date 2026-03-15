from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.daily_digest import DailyDigest
from app.schemas.digest import DigestRead

router = APIRouter(prefix='/api/digests', tags=['digests'])


@router.get('', response_model=list[DigestRead])
def list_digests(db: Session = Depends(get_db)):
    return db.query(DailyDigest).order_by(DailyDigest.date.desc()).all()


@router.get('/{digest_date}', response_model=DigestRead)
def get_digest(digest_date: date, db: Session = Depends(get_db)):
    digest = db.query(DailyDigest).filter(DailyDigest.date == digest_date).first()
    if not digest:
        raise HTTPException(status_code=404, detail='Digest not found')
    return digest
