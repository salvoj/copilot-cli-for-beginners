import sys
from typing import Callable

from books import Book, BookCollection
from utils import show_books


# Global collection instance
collection = BookCollection()




def handle_list() -> None:
    books = collection.list_books()
    show_books(books)


def handle_add() -> None:
    print("\nAdd a New Book\n")

    while True:
        title = input("Title: ").strip()
        if title:
            break
        print("Title cannot be empty.")

    while True:
        author = input("Author: ").strip()
        if author:
            break
        print("Author cannot be empty.")

    while True:
        year_str = input("Year: ").strip()
        if not year_str:
            print("Year cannot be empty.")
            continue
        try:
            year = int(year_str)
            if year <= 0:
                print("Year must be a positive integer.")
                continue
            break
        except ValueError:
            print("Year must be a valid integer.")

    try:
        collection.add_book(title, author, year)
        print("\nBook added successfully.\n")
    except Exception as e:
        print(f"\nError: {e}\n")


def handle_remove() -> None:
    print("\nRemove a Book\n")

    title = input("Enter the title of the book to remove: ").strip()
    collection.remove_book(title)

    print("\nBook removed if it existed.\n")


def handle_find() -> None:
    print("\nSearch Books\n")

    query = input("Enter a title or author: ").strip()
    books = collection.search_books(query)

    show_books(books)


def show_help() -> None:
    print("""
Book Collection Helper

Commands:
  list           - Show all books
  add            - Add a new book
  remove         - Remove a book by title
  find           - Search books by title or author
  list_by_year   - List books by publication year range (usage: list_by_year <start> <end>)
  help           - Show this help message
""")


def handle_list_by_year() -> None:
    if len(sys.argv) < 4:
        print("Usage: list_by_year <start> <end>")
        return
    try:
        start = int(sys.argv[2])
        end = int(sys.argv[3])
    except ValueError:
        print("Start and end years must be integers.")
        return
    books = collection.list_by_year(start, end)
    show_books(books)

COMMAND_HANDLERS: dict[str, Callable[[], None]] = {
    "list": handle_list,
    "add": handle_add,
    "remove": handle_remove,
    "find": handle_find,
    "list_by_year": handle_list_by_year,
    "help": show_help,
}


def main() -> None:
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    handler = COMMAND_HANDLERS.get(command)
    if handler is None:
        print("Unknown command.\n")
        show_help()
        return

    handler()


if __name__ == "__main__":
    main()
