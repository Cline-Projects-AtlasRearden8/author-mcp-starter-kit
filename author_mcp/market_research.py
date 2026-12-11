"""Market Research Tracker for the Author MCP Starter Template."""

from __future__ import annotations

from pydantic import BaseModel, Field


class KeywordData(BaseModel):
    """Keyword research result."""
    keyword: str = Field(..., description="Search keyword phrase")
    search_volume: int = Field(..., description="Monthly search volume")
    competition: float = Field(..., ge=0, le=1, description="Compiculty score 0-1")
    trend: str = Field("stable", description="trend: up/down/stable")
    suggested_bid: float | None = Field(None, description="Suggested CPC bid")


class CompetitorInfo(BaseModel):
    """Competitor book information."""
    asin: str = Field(..., description="Amazon ASIN")
    title: str = Field(..., description="Book title")
    price: float = Field(..., description="Current price")
    rating: float = Field(..., ge=0, le=5, description="Average rating")
    reviews: int = Field(..., description="Number of reviews")
    best_rank: int | None = Field(None, description="Best Sellers Rank")


class MarketResearchTracker:
    """Track market research data for author insights."""

    def __init__(self):
        self.keywords: list[KeywordData] = []
        self.competitors: list[CompetitorInfo] = []

    def add_keyword(self, keyword: str, search_volume: int, competition: float,
                    trend: str = "stable", suggested_bid: float | None = None) -> None:
        """Add a keyword research result."""
        data = KeywordData(
            keyword=keyword,
            search_volume=search_volume,
            competition=competition,
            trend=trend,
            suggested_bid=suggested_bid,
        )
        self.keywords.append(data)

    def add_competitor(self, asin: str, title: str, price: float, rating: float,
                       reviews: int, best_rank: int | None = None) -> None:
        """Add competitor book information."""
        info = CompetitorInfo(
            asin=asin,
            title=title,
            price=price,
            rating=rating,
            reviews=reviews,
            best_rank=best_rank,
        )
        self.competitors.append(info)

    def get_high_volume_keywords(self, min_volume: int = 1000) -> list[KeywordData]:
        """Get keywords above a minimum search volume."""
        return [k for k in self.keywords if k.search_volume >= min_volume]

    def get_top_competitors(self, min_reviews: int = 100) -> list[CompetitorInfo]:
        """Get competitors with above minimum review count."""
        return [c for c in self.competitors if c.reviews >= min_reviews]

    def to_dict(self) -> dict:
        """Serialize to dict for JSON export."""
        return {
            "keywords": [k.model_dump() for k in self.keywords],
            "competitors": [c.model_dump() for c in self.competitors],
        }