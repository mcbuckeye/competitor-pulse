from datetime import datetime
from pydantic import BaseModel


class CompanyBase(BaseModel):
    name: str
    ticker: str
    sector: str | None = None
    description: str | None = None
    website: str | None = None


class CompanyCreate(CompanyBase):
    pass


class CompanyRead(CompanyBase):
    id: int
    is_tracked: bool
    added_at: datetime

    class Config:
        from_attributes = True
