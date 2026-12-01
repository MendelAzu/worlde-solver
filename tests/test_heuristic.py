"""Tests for the heuristic baseline and the evaluation runner."""
import pytest

from wordle.evaluate import evaluate, play_game
from wordle.feedback import feedback
from wordle.heuristic import HeuristicSolver, letter_frequencies, score
from wordle.words import load_english

WORDS = ["crane", "slate", "those", "geese", "plumb", "crate", "grate"]


def test_letter_frequencies_count_once_per_word():
    freq = letter_frequencies(["geese", "those"])
    assert freq["e"] == 2 and freq["g"] == 1


def test_score_ignores_repeated_letters():
    freq = letter_frequencies(["geese"])
    assert score("geese", freq) == 3   # g, e, s once each


def test_picks_highest_scoring_word():
    s = HeuristicSolver(["aaaaa", "abcde", "abcdf", "abxyz"])
    assert s.next_guess() in ("abcde", "abcdf")


def test_update_shrinks_candidates_and_keeps_answer():
    s = HeuristicSolver(WORDS)
    s.update("crane", feedback("crane", "grate"))
    assert "grate" in s.candidates and len(s.candidates) < len(WORDS)


def test_reset_restores_candidates():
    s = HeuristicSolver(WORDS)
    s.update("crane", feedback("crane", "grate"))
    s.reset()
    assert s.candidates == WORDS


def test_bad_pool_rejected():
    with pytest.raises(ValueError):
        HeuristicSolver(WORDS, guess_pool="nope")


def test_inconsistent_feedback_raises():
    s = HeuristicSolver(["crane"])
    s.update("crane", (0, 0, 0, 0, 0))
    with pytest.raises(RuntimeError):
        s.next_guess()


def test_play_game_solves_small_list():
    s = HeuristicSolver(WORDS)
    used, made, _ = play_game(s, "grate", WORDS)
    assert used is not None and used == made <= 6


def test_evaluate_solves_every_word_in_small_list():
    res = evaluate(HeuristicSolver(WORDS), WORDS, WORDS)
    assert not res.failures and len(res.guesses_per_word) == len(WORDS)
    assert sum(res.distribution().values()) == len(WORDS)


def test_full_english_list_solves_most_words():
    answers, allowed = load_english()
    res = evaluate(HeuristicSolver(answers, allowed), answers[:200], allowed)
    assert len(res.failures) / 200 < 0.1
