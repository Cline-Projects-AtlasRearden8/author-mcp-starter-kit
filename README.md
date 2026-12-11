# Author MCP Starter Template

A turnkey MCP server starter template for authors who want to automate their writing business without coding from scratch. Includes book metadata manager, market research tracker, KDP sales dashboard, and promotion scheduler.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the MCP server
python -m author_mcp.mcp_server

# 3. Access the web interface at http://localhost:8000
# 4. Health check at http://localhost:8000/health
```

## Features

- **Book Metadata Manager**: Store and manage book information (title, ASIN, description, tags, genre, series) with CRUD operations and local JSON storage
- **Market Research Tracker**: Track keyword research (search volume, competition, trend, suggested bid) and competitor information (ASIN, price, rating, reviews, best rank) with filtering by volume and review count
- **KDP Sales Dashboard**: Scan and display Amazon KDP sales data with report entries, daily sales queries, and totals. Supports adding reports, getting sales for date ranges, and computing total sales/royalty
- **Promotion Scheduler**: Schedule and track book promotion events with start/end dates, discount percentages, and ASIN associations. Supports getting upcoming promotions (within N days), active promotions, and sorting by start date

## For Whom

Beginner and intermediate AI authors, self-publishers on KDP, and educator-authors who need practical automation without a development team. Ideal for authors who currently cope with disconnected spreadsheets and want to centralize their data.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

See LICENSE for full text.