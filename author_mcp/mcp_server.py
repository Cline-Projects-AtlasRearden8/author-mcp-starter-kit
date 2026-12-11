"""MCP server entry point for the Author Starter Template."""

from author_mcp.book_metadata import BookMetadataManager
from author_mcp.market_research import MarketResearchTracker
from author_mcp.kdp_dashboard import KDPScanner
from author_mcp.promotion_scheduler import PromotionScheduler


def main():
    """Run the MCP server with author tools."""
    import argparse
    import uvicorn

    parser = argparse.ArgumentParser(description="Author MCP Server")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host")
    parser.add_argument("--port", type=int, default=8000, help="Bind port")
    args = parser.parse_args()

    # Initialize tools (in a real implementation, these would connect to data sources)
    metadata = BookMetadataManager()
    research = MarketResearchTracker()
    kdp = KDPScanner()
    promotions = PromotionScheduler()

    print("Author MCP Server starting...")
    print(f"  Book Metadata Manager: {metadata}")
    print(f"  Market Research Tracker: {research}")
    print(f"  KDP Sales Dashboard: {kdp}")
    print(f"  Promotion Scheduler: {promotions}")
    print(f"Server running at http://{args.host}:{args.port}")

    uvicorn.run("author_mcp.mcp_server:app", host=args.host, port=args.port, reload=False)


# Minimal FastAPI app for the MCP server
from fastapi import FastAPI

app = FastAPI(title="Author MCP Starter Template", version="0.1.0")


@app.get("/")
async def root():
    return {"message": "Author MCP Starter Template is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}