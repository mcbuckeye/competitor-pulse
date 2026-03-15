from datetime import date, datetime
from typing import Literal
from pydantic import BaseModel
from app.schemas.company import CompanyRead


class FeedItem(BaseModel):
    item_type: Literal['news', 'sec', 'trial']
    item_date: datetime | date
    company: CompanyRead
    payload: dict


class StatsResponse(BaseModel):
    companies_tracked: int
    items_today: int
    items_this_week: int
    total_items: int
    last_update: datetime | None
