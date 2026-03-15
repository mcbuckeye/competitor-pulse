from datetime import date, datetime, timezone
from sqlalchemy import Boolean, Date, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base


class DailyDigest(Base):
    __tablename__ = 'daily_digests'

    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, unique=True, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    sent: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
