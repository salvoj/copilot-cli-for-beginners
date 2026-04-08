import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import utils


def test_get_user_choice_retries_on_empty_input(monkeypatch, capsys):
    responses = iter(["", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    choice = utils.get_user_choice()

    assert choice == "2"
    assert "Please enter a menu option." in capsys.readouterr().out


def test_get_user_choice_retries_on_non_numeric_input(monkeypatch, capsys):
    responses = iter(["abc", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    choice = utils.get_user_choice()

    assert choice == "4"
    assert "Please enter a number between 1 and 5." in capsys.readouterr().out


def test_get_book_details_retries_on_empty_title(monkeypatch, capsys):
    responses = iter(["", "Dune", "Frank Herbert", "1965"])
    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    title, author, year = utils.get_book_details()

    assert (title, author, year) == ("Dune", "Frank Herbert", 1965)
    assert "Title cannot be empty." in capsys.readouterr().out


def test_get_book_details_defaults_invalid_year_to_zero(monkeypatch, capsys):
    responses = iter(["Dune", "Frank Herbert", "not-a-year"])
    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    title, author, year = utils.get_book_details()

    assert (title, author, year) == ("Dune", "Frank Herbert", 0)
    assert "Invalid year. Defaulting to 0." in capsys.readouterr().out
