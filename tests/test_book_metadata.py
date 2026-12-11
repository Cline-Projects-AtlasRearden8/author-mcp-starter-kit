"""Tests for BookMetadataManager — no external dependencies."""

from author_mcp.book_metadata import BookMetadata, BookMetadataManager


def test_book_metadata_creation():
    """Test that BookMetadata can be created and validated."""
    meta = BookMetadata(
        title="The AI Manual",
        author="Dylan Asdale",
        asin="B09N8K8VXH",
        description="A beginner's guide to AI",
        tags=["AI", "beginner", "coding"],
        genre="Nonfiction",
    )
    assert meta.title == "The AI Manual"
    assert meta.author == "Dylan Asdale"
    assert meta.asin == "B09N8K8VXH"
    assert meta.genre == "Nonfiction"
    assert meta.tags == ["AI", "beginner", "coding"]


def test_book_metadata_defaults():
    """Test BookMetadata with default values."""
    meta = BookMetadata(title="Test Book", author="Test Author")
    assert meta.description == ""
    assert meta.tags == []
    assert meta.genre == ""
    assert meta.language == "en"


def test_manager_add_and_get():
    """Test adding and retrieving a book via BookMetadataManager."""
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "books.json")
        mgr = BookMetadataManager(storage_path=path)

        meta = BookMetadata(title="Test Book", author="Test Author", asin="B09X")
        mgr.add(meta)

        retrieved = mgr.get("B09X")
        assert retrieved is not None
        assert retrieved.title == "Test Book"

        retrieved2 = mgr.get("Nonexistent")
        assert retrieved2 is None


def test_manager_list():
    """Test listing all books."""
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "books.json")
        mgr = BookMetadataManager(storage_path=path)

        mgr.add(BookMetadata(title="Book 1", author="Author 1", asin="A1"))
        mgr.add(BookMetadata(title="Book 2", author="Author 2", asin="A2"))

        all_books = mgr.list()
        assert len(all_books) == 2


def test_manager_update():
    """Test updating a book's metadata."""
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "books.json")
        mgr = BookMetadataManager(storage_path=path)

        mgr.add(BookMetadata(title="Original", author="Author", asin="U1"))
        mgr.update(BookMetadata(title="Updated", author="Author", asin="U1"))

        updated = mgr.get("U1")
        assert updated.title == "Updated"


def test_manager_delete():
    """Test deleting a book."""
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "books.json")
        mgr = BookMetadataManager(storage_path=path)

        mgr.add(BookMetadata(title="ToDelete", author="Author", asin="D1"))
        assert mgr.get("D1") is not None

        mgr.delete("D1")
        assert mgr.get("D1") is None