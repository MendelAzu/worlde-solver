"""This file is used to run simulated games to check for certain errors"""
import pytest

from wordle.game import WordleGame

WORDS = ["crane", "slate", "those", "geese", "plumb"]


def test_win_on_first_guess():
    game = WordleGame("crane", WORDS)
    assert game.guess("crane") == (2, 2, 2, 2, 2)
    assert game.is_won() and game.is_over()


def test_lose_after_six_guesses():
    game = WordleGame("crane", WORDS)
    for _ in range(6):
        game.guess("plumb")
    assert not game.is_won()
    assert game.is_over()


def test_invalid_guess_raises_and_does_not_count():
    game = WordleGame("crane", WORDS)
    with pytest.raises(ValueError):
        game.guess("zzzzz")
    assert len(game.history) == 0


def test_cannot_guess_after_game_over():
    game = WordleGame("crane", WORDS)
    game.guess("crane")
    with pytest.raises(RuntimeError):
        game.guess("slate")


def test_history_records_guesses_and_patterns():
    game = WordleGame("those", WORDS)
    game.guess("geese")
    assert game.history == [("geese", (0, 0, 0, 2, 2))]


def test_guess_is_case_insensitive():
    game = WordleGame("crane", WORDS)
    assert game.guess("CRANE") == (2, 2, 2, 2, 2)