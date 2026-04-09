import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path, monkeypatch):
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False

def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False


def test_search_books_matches_title_partial_case_insensitive():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    collection.add_book("Dune", "Frank Herbert", 1965)

    results = collection.search_books("hob")

    assert len(results) == 1
    assert results[0].title == "The Hobbit"


def test_search_books_matches_author_partial_case_insensitive():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    collection.add_book("Children of Dune", "Frank Herbert", 1976)
    collection.add_book("Neuromancer", "William Gibson", 1984)

    results = collection.search_books("HERB")

    assert len(results) == 2
    assert {book.title for book in results} == {"Dune", "Children of Dune"}


def test_search_books_returns_empty_list_when_no_matches():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    results = collection.search_books("Asimov")

    assert results == []

def test_list_by_year_inclusive():
    collection = BookCollection()
    collection.books = [
        books.Book(title="Book1", author="A", year=1990),
        books.Book(title="Book2", author="B", year=2000),
        books.Book(title="Book3", author="C", year=2010),
    ]
    # Inclusive range
    results = collection.list_by_year(1990, 2000)
    assert {b.title for b in results} == {"Book1", "Book2"}

def test_list_by_year_empty_when_no_match():
    collection = BookCollection()
    collection.books = [
        books.Book(title="Book1", author="A", year=1990),
        books.Book(title="Book2", author="B", year=2000),
    ]
    results = collection.list_by_year(2011, 2020)
    assert results == []

def test_list_by_year_start_greater_than_end():
    collection = BookCollection()
    collection.books = [
        books.Book(title="Book1", author="A", year=1990),
    ]
    results = collection.list_by_year(2000, 1990)
    assert results == []
