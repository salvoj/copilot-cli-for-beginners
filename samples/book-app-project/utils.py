def print_menu() -> None:
    print("\n📚 Book Collection App")
    print("1. Add a book")
    print("2. List books")
    print("3. Mark book as read")
    print("4. Remove a book")
    print("5. Exit")


def get_user_choice() -> str:
    while True:
        choice = input("Choose an option (1-5): ").strip()

        if not choice:
            print("Please enter a menu option.")
            continue

        if not choice.isdigit():
            print("Please enter a number between 1 and 5.")
            continue

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Please enter a number between 1 and 5.")
            continue

        return choice


def get_book_details() -> tuple[str, str, int]:
    """
    Prompt the user for book details: title, author, and publication year.

    Returns:
        tuple: (title, author, year)
            title (str): The book title (non-empty, user is re-prompted until provided).
            author (str): The book author (may be empty).
            year (int): The publication year. If input is invalid, defaults to 0.
    """
    while True:
        title = input("Enter book title: ").strip()
        if title:
            break

        print("Title cannot be empty.")

    author = input("Enter author: ").strip()

    year_input = input("Enter publication year: ").strip()
    try:
        year = int(year_input)
    except ValueError:
        print("Invalid year. Defaulting to 0.")
        year = 0

    return title, author, year


from typing import Sequence, Any

def show_books(books: Sequence[Any]) -> None:
    """Display books in a user-friendly format."""
    if not books:
        print("No books found.")
        return

    print("\nYour Book Collection:\n")
    for index, book in enumerate(books, start=1):
        status = "✓" if getattr(book, 'read', False) else " "
        print(f"{index}. [{status}] {book.title} by {book.author} ({book.year})")
    print()
