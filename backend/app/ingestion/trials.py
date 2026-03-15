from datetime import date
import httpx
from sqlalchemy.orm import Session
from app.models.clinical_trial import ClinicalTrial


def fetch_trials(company_name: str):
    url = 'https://clinicaltrials.gov/api/query/study_fields'
    params = {
        'expr': company_name,
        'fields': 'NCTId,BriefTitle,Phase,OverallStatus,Condition,LastUpdatePostDate',
        'min_rnk': 1,
        'max_rnk': 10,
        'fmt': 'json',
    }
    with httpx.Client(timeout=20) as client:
        response = client.get(url, params=params)
        response.raise_for_status()
        return response.json()


def ingest_trials_for_company(db: Session, company):
    data = fetch_trials(company.name)
    studies = data.get('StudyFieldsResponse', {}).get('StudyFields', [])
    created = 0
    for study in studies:
        trial_id = (study.get('NCTId') or [''])[0]
        if not trial_id:
            continue
        exists = db.query(ClinicalTrial).filter(ClinicalTrial.company_id == company.id, ClinicalTrial.trial_id == trial_id).first()
        if exists:
            continue
        updated = (study.get('LastUpdatePostDate') or [None])[0]
        db.add(ClinicalTrial(
            company_id=company.id,
            trial_id=trial_id,
            title=(study.get('BriefTitle') or ['Untitled Trial'])[0],
            phase=(study.get('Phase') or [None])[0],
            status=(study.get('OverallStatus') or [None])[0],
            condition=', '.join(study.get('Condition') or []),
            last_updated=date.fromisoformat(updated) if updated else None,
            url=f'https://clinicaltrials.gov/study/{trial_id}',
        ))
        created += 1
    db.commit()
    return created
