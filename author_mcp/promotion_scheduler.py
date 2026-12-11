"""Promotion Scheduler for the Author MCP Starter Template."""

from __future__ import annotations

from datetime import datetime, timedelta
from pydantic import BaseModel, Field


class PromotionEvent(BaseModel):
    """A single promotion event."""
    id: str = Field(..., description="Unique event ID")
    name: str = Field(..., description="Promotion name/campaign title")
    start_date: datetime = Field(..., description="Start datetime")
    end_date: datetime = Field(..., description="End datetime")
    discount_percent: float = Field(0, ge=0, le=100, description="Discount percentage")
    asin: str | None = Field(None, description="Optional ASIN if tied to a book")
    notes: str = Field("", description="Optional notes")


class PromotionScheduler:
    """Schedule and track book promotions."""

    def __init__(self):
        self.events: list[PromotionEvent] = []
        self.next_id: int = 1

    def schedule(
        self,
        name: str,
        start_date: datetime,
        end_date: datetime,
        discount_percent: float = 0,
        asin: str | None = None,
        notes: str = "",
    ) -> str:
        """Schedule a new promotion event."""
        event = PromotionEvent(
            id=str(self.next_id),
            name=name,
            start_date=start_date,
            end_date=end_date,
            discount_percent=discount_percent,
            asin=asin,
            notes=notes,
        )
        self.next_id += 1
        self.events.append(event)
        # Sort by start date
        self.events.sort(key=lambda e: e.start_date)
        return event.id

    def get_upcoming(self, days: int = 30) -> list[PromotionEvent]:
        """Get promotions starting within the next N days."""
        now = datetime.now()
        cutoff = now + timedelta(days=days)
        return [
            e for e in self.events
            if now <= e.start_date <= cutoff
        ]

    def get_active(self) -> list[PromotionEvent]:
        """Get currently active promotions."""
        now = datetime.now()
        return [
            e for e in self.events
            if e.start_date <= now <= e.end_date
        ]

    def get_upcoming(self, days: int = 30) -> list[PromotionEvent]:
        """Get promotions starting within the next N days."""
        now = datetime.now()
        cutoff = now + timedelta(days=days)
        return [e for e in self.events if now <= e.start_date <= cutoff]

    def resize(self) -> None:
        """Sort events by start date."""
        self.events.sort(key=lambda e: e.start_date)

    def to_dict(self) -> dict:
        """Serialize to dict for JSON export."""
        return {
            "events": [e.model_dump() for e in self.events],
            "next_id": self.next_id,
        }