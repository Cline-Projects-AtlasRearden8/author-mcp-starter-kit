"""Tests for MarketResearchTracker — no external dependencies."""

from author_mcp.market_research import KeywordData, CompetitorInfo, MarketResearchTracker


def test_keyword_data_creation():
    """Test KeywordData creation and validation."""
    kw = KeywordData(
        keyword="artificial intelligence",
        search_volume=5000,
        competition=0.65,
        trend="up",
        suggested_bid=2.49,
    )
    assert kw.keyword == "artificial intelligence"
    assert kw.search_volume == 5000
    assert kw.competition == 0.65
    assert kw.trend == "up"
    assert kw.suggested_bid == 2.49


def test_keyword_data_defaults():
    """Test KeywordData with default trend."""
    kw = KeywordData(keyword="test", search_volume=100, competition=0.3)
    assert kw.trend == "stable"


def test_competitor_info_creation():
    """Test CompetitorInfo creation and validation."""
    comp = CompetitorInfo(
        asin="B09N8K8VXH",
        title="The AI Manual",
        price=29.99,
        rating=4.5,
        reviews=128,
        best_rank=1234,
    )
    assert comp.asin == "B09N8K8VXH"
    assert comp.title == "The AI Manual"
    assert comp.price == 29.99
    assert comp.rating == 4.5
    assert comp.reviews == 128


def test_competitor_info_defaults():
    """Test CompetitorInfo with default best_rank."""
    comp = CompetitorInfo(asin="B09X", title="Test", price=19.99, rating=4.0, reviews=10)
    assert comp.best_rank is None


def test_tracker_add_keyword():
    """Test adding keywords to tracker."""
    tracker = MarketResearchTracker()
    tracker.add_keyword("python programming", 3000, 0.5, "up", 3.99)
    assert len(tracker.keywords) == 1
    assert tracker.keywords[0].keyword == "python programming"


def test_tracker_add_competitor():
    """Test adding competitors to tracker."""
    tracker = MarketResearchTracker()
    tracker.add_competitor("B09X", "Test Book", 24.99, 4.2, 57)
    assert len(tracker.competitors) == 1


def test_tracker_get_high_volume_keywords():
    """Test filtering keywords by minimum volume."""
    tracker = MarketResearchTracker()
    tracker.add_keyword("short term", 50, 0.3)
    tracker.add_keyword("long term", 5000, 0.7)

    high_vol = tracker.get_high_volume_keywords(min_volume=1000)
    assert len(high_vol) == 1
    assert high_vol[0].keyword == "long term"


def test_tracker_get_top_competitors():
    """Test filtering competitors by minimum reviews."""
    tracker = MarketResearchTracker()
    tracker.add_competitor("B09A", "Book A", 19.99, 4.0, 50)
    tracker.add_competitor("B09B", "Book B", 29.99, 4.5, 200)

    top = tracker.get_top_competitors(min_reviews=100)
    assert len(top) == 1
    assert top[0].title == "Book B"