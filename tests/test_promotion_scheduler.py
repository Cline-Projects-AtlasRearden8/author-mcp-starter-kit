"""Tests for PromotionScheduler — no external dependencies."""

from datetime import datetime, timedelta
from author_mcp.promotion_scheduler import PromotionEvent, PromotionScheduler


def test_promotion_event_creation():
    """Test PromotionEvent creation and validation."""
    start = datetime.now()
    end = start + timedelta(days=7)
    event = PromotionEvent(
        id="evt-001",
        name="Summer Sale",
        start_date=start,
        end_date=end,
        discount_percent=25.0,
    )
    assert event.name == "Summer Sale"
    assert event.discount_percent == 25.0


def test_scheduler_schedule():
    """Test scheduling a promotion event."""
    scheduler = PromotionScheduler()
    start = datetime.now()
    end = start + timedelta(days=7)
    eid = scheduler.schedule(
        name="Winter Promotion",
        start_date=start,
        end_date=end,
        discount_percent=15.0,
        asin="B09N8K8VXH",
        notes="Holiday discount",
    )
    assert eid == "1"
    assert len(scheduler.events) == 1
    assert scheduler.events[0].name == "Winter Promotion"


def test_scheduler_get_upcoming():
    """Test getting upcoming promotions."""
    scheduler = PromotionScheduler()
    now = datetime.now()

    # Promo starting tomorrow
    start1 = now + timedelta(days=1)
    end1 = start1 + timedelta(days=3)
    scheduler.schedule("Future Promo", start1, end1)

    # Promo starting 60 days from now (outside 30-day window)
    start2 = now + timedelta(days=60)
    end2 = start2 + timedelta(days=3)
    scheduler.schedule("Distant Promo", start2, end2)

    upcoming = scheduler.get_upcoming(days=30)
    assert len(upcoming) == 1
    assert upcoming[0].name == "Future Promo"


def test_scheduler_get_active():
    """Test getting currently active promotions."""
    scheduler = PromotionScheduler()
    now = datetime.now()

    # Active promo
    start1 = now - timedelta(days=1)
    end1 = now + timedelta(days=3)
    scheduler.schedule("Active Promo", start1, end1)

    # Future promo
    start2 = now + timedelta(days=5)
    end2 = start2 + timedelta(days=3)
    scheduler.schedule("Future Promo", start2, end2)

    active = scheduler.get_active()
    assert len(active) == 1
    assert active[0].name == "Active Promo"


def test_scheduler_resize():
    """Test that events are sorted by start date."""
    scheduler = PromotionScheduler()
    now = datetime.now()

    # Add events in reverse order
    start3 = now + timedelta(days=5)
    end3 = start3 + timedelta(days=3)
    scheduler.schedule("Late", start3, end3)

    start1 = now + timedelta(days=1)
    end1 = start1 + timedelta(days=3)
    scheduler.schedule("Early", start1, end1)

    start2 = now + timedelta(days=3)
    end2 = start2 + timedelta(days=3)
    scheduler.schedule("Middle", start2, end2)

    upcoming = scheduler.get_upcoming(days=30)
    assert upcoming[0].name == "Early"
    assert upcoming[1].name == "Middle"
    assert upcoming[2].name == "Late"