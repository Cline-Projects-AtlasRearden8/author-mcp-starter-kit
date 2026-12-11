"""Tests for KDPScanner — no external dependencies."""

from author_mcp.kdp_dashboard import KDPScanner, KDPReport


def test_kdp_report_creation():
    """Test KDPReport creation and validation."""
    report = KDPReport(
        date="2024-01-15",
        sales=12,
        royalty=45.50,
        units=12,
        kindle_unlimited=3,
        pages_read=345,
    )
    assert report.sales == 12
    assert report.royalty == 45.50


def test_kdp_scanner_creation():
    """Test KDPScanner creation."""
    scanner = KDPScanner(asin="B09N8K8VXH")
    assert scanner.asin == "B09N8K8VXH"


def test_kdp_scanner_add_report():
    """Test adding reports to scanner."""
    scanner = KDPScanner()
    report = KDPReport(date="2024-01-15", sales=12, royalty=45.50)
    scanner.add_report(report)
    assert len(scanner.reports) == 1
    assert scanner.total_sales == 12
    assert scanner.total_royalty == 45.50


def test_kdp_scanner_multiple_reports():
    """Test multiple reports accumulate totals."""
    scanner = KDPScanner()
    r1 = KDPReport(date="2024-01-15", sales=10, royalty=35.00)
    r2 = KDPReport(date="2024-01-16", sales=15, royalty=52.50)
    scanner.add_report(r1)
    scanner.add_report(r2)
    assert scanner.total_sales == 25
    assert scanner.total_royalty == 87.50


def test_kdp_scanner_daily_sales():
    """Test getting daily sales for a date range."""
    from datetime import datetime, timedelta

    scanner = KDPScanner()
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    r1 = KDPReport(date=today, sales=5, royalty=15.00)
    r2 = KDPReport(date=yesterday, sales=3, royalty=10.00)
    scanner.add_report(r1)
    scanner.add_report(r2)

    daily = scanner.get_daily_sales(days=2)
    assert len(daily) == 2
    assert daily[0].sales + daily[1].sales == 8


def test_kdp_scanner_totals():
    """Test getting total sales and royalty."""
    scanner = KDPScanner()
    r1 = KDPReport(date="2024-01-15", sales=10, royalty=35.00)
    r2 = KDPReport(date="2024-01-16", sales=20, royalty=70.00)
    scanner.add_report(r1)
    scanner.add_report(r2)

    total_sales, total_royalty = scanner.get_total()
    assert total_sales == 30
    assert total_royalty == 105.00