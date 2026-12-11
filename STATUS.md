# Author MCP Starter Template - STATUS

## What Was Built

MCP server starter template for authors who want to automate their writing business without coding from scratch. Includes:

- **Book Metadata Manager** (`author_mcp/book_metadata.py`): Manage book metadata (title, ASIN, description, tags, genre, series) with CRUD operations and local JSON storage
- **Market Research Tracker** (`author_mcp/market_research.py`): Track keyword research (search volume, competition, trend, suggested bid) and competitor information (ASIN, price, rating, reviews, best rank) with filtering by volume and review count
- **KDP Sales Dashboard** (`author_mcp/kdp_dashboard.py`): Scan and display Amazon KDP sales data with report entries, daily sales queries, and totals. Supports adding reports, getting sales for date ranges, and computing total sales/royalty
- **Promotion Scheduler** (`author_mcp/promotion_scheduler.py`): Schedule and track book promotion events with start/end dates, discount percentages, and ASIN associations. Supports getting upcoming promotions (within N days), active promotions, and sorting by start date. Fixed duplicate `get_upcoming` method

Also includes:
- `author_mcp/mcp_server.py`: FastAPI-based MCP server with `/` and `/health` endpoints
- `author_mcp/__init__.py`: Package init with version
- `requirements.txt`: Dependencies (fastapi, uvicorn, pydantic, pytest)
- `README.md`: Documentation with Quick Start, Features, For Whom, License
- `LICENSE`: MIT License with Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md`: Idea specification with VERDICT: BUILD
- `tests/`: 25 pytest tests across 4 test files (book_metadata, market_research, kdp_dashboard, promotion_scheduler)

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the MCP server
python -m author_mcp.mcp_server

# 3. Access the web interface at http://localhost:8000
# 4. Health check at http://localhost:8000/health
```

## Verification Results

- All 25 pytest tests pass: `python3 -m pytest tests/ -v` → 25 passed
- MCP server imports successfully: `from author_mcp.mcp_server import app` → OK
- LICENSE file has correct copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README.md has Usage section with copy-paste commands
- No stubs, TODOs, or placeholder content in source files (duplicate `get_upcoming` removed from promotion_scheduler.py)
- No .github/workflows files created
- No secrets or API keys in any files
- Promotion scheduler duplicate method fixed

## Known Gaps

- KDP scanner and market research tracker require external API integration (Amazon PA-API, Google Keyword Planner) — currently use in-memory/local data
- No persistent database backend (currently JSON file-based only)
- Web UI not yet implemented — MCP server is API-only
- Promotion scheduler date logic uses system time; timezone support not implemented
- No deployment scripts or Docker configuration