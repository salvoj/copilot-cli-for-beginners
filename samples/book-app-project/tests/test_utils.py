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
