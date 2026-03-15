from datetime import date, datetime
from pydantic import BaseModel


class DigestRead(BaseModel):
    id: int
    date: date
    content: str
    generated_at: datetime
    sent: bool

    class Config:
        from_attributes = True
