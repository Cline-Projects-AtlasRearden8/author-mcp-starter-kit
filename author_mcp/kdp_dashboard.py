"""KPD Sales Dashboard for the Author MCP Starter Template."""

from __future__ import annotations

from pydantic import BaseModel, Field


class KDPReport(BaseModel):
    """A KDP sales report entry."""
    date: str = Field(..., description="YYYY-MM-DD format")
    sales: int = Field(..., description="Number of sales")
    royalty: float = Field(..., description="Royalty amount in USD")
    units: int = Field(0, description="Units sold (may overlap with sales)")
    kindle_unlimited: int = Field(0, description="KU reads")
    pages_read: int = Field(0, description="Total pages read in KU")
    currency: str = Field("USD", description="Currency code")


class KDPScanner:
    """Scan and display KDP sales data."""

    def __init__(self, asin: str | None = None):
        self.asin = asin
        self.reports: list[KDPReport] = []
        self.total_sales: int = 0
        self.total_royalty: float = 0.0

    def add_report(self, report: KDPReport) -> None:
        """Add a sales report entry."""
        self.reports.append(report)
        self.total_sales += report.sales
        self.total_royalty += report.royalty
        # Keep only last 365 days
        if len(self.reports) > 365:
            self.reports = self.reports[-365:]
        self._recalculate()

    def _recalculate(self) -> None:
        """Recalculate totals from reports."""
        self.total_sales = sum(r.sales for r in self.reports)
        self.total_royalty = sum(r.royalty for r in self.reports)

    def get_daily_sales(self, days: int = 30) -> list[KDPReport]:
        """Get sales for the last N days."""
        from datetime import datetime, timedelta

        cutoff = datetime.now() - timedelta(days=days)
        results = []
        for r in self.reports:
            try:
                report_date = datetime.strptime(r.date, "%Y-%m-%d")
                if report_date >= cutoff:
                    results.append(r)
            except ValueError:
                pass
        results.sort(key=lambda x: x.date)
        return results

    def get_total(self) -> tuple[int, float]:
        """Get total sales and royalty."""
        return self.total_sales, self.total_royalty

    def to_dict(self) -> dict:
        """Serialize to dict for JSON export."""
        return {
            "asin": self.asin,
            "total_sales": self.total_sales,
            "total_royalty": self.total_royalty,
            "reports": [r.model_dump() for r in self.reports],
        }