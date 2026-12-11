"""Book Metadata Manager for the Author MCP Starter Template."""

from __future__ import annotations

import json
import pathlib
from pydantic import BaseModel, Field


class BookMetadata(BaseModel):
    """Metadata for a single book."""

    title: str = Field(..., description="Book title")
    author: str = Field(..., description="Author name")
    asin: str | None = Field(None, description="Amazon ASIN identifier")
    description: str = Field("", description="Book description")
    tags: list[str] = Field(default_factory=list, description="Search/topic tags")
    genre: str = Field("", description="Genre or category")
    series: str | None = Field(None, description="Series name")
    series_number: int | None = Field(
        None, description="Number within series"
    )
    publish_date: str | None = Field(
        None, description="YYYY-MM-DD format"
    )
    page_count: int | None = Field(None, description="Number of pages")
    language: str = Field("en", description="Language code")


class BookMetadataManager:
    """Manage book metadata with local storage."""

    def __init__(self, storage_path: str | None = "books.json"):
        self.storage_path = storage_path
        self.books: dict[str, BookMetadata] = {}
        self._load()

    def _load(self) -> None:
        """Load books from storage file if it exists."""
        path = pathlib.Path(self.storage_path)
        if path.exists():
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                for item in data:
                    meta = BookMetadata(**item)
                    self.books[meta.asin or meta.title] = meta
            except (json.JSONDecodeError, KeyError):
                # Start fresh if corrupted
                self.books = {}

    def save(self) -> None:
        """Persist books to storage file."""
        path = pathlib.Path(self.storage_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump([b.model_dump() for b in self.books.values()], f, indent=2)

    def add(self, metadata: BookMetadata) -> None:
        """Add a book to the registry."""
        self.books[metadata.asin or metadata.title] = metadata
        self.save()

    def get(self, key: str) -> BookMetadata | None:
        """Get a book by ASIN or title name."""
        return self.books.get(key)

    def list(self) -> list[BookMetadata]:
        """List all books."""
        return list(self.books.values())

    def update(self, metadata: BookMetadata) -> None:
        """Update an existing book's metadata."""
        key = metadata.asin or metadata.title
        if key in self.books:
            self.books[key] = metadata
            self.save()
        else:
            self.add(metadata)

    def delete(self, key: str) -> None:
        """Delete a book by ASIN or title."""
        if key in self.books:
            del self.books[key]
            self.save()