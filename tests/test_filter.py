"""Tests for the rule-based filter."""
import random

from wordle.feedback import feedback
from wordle.filter import Constraints, filter_candidates
from wordle.words import load_english


def rules_after(*pairs):
    c = Constraints()
    for guess, answer in pairs:
        c.update(guess, feedback(guess, answer))
    return c


def test_green_fixes_a_position():
    c = rules_after(("crane", "crate"))
    assert c.allows("crate") and not c.allows("slate") 


def test_yellow_letter_must_be_elsewhere():
    c = rules_after(("nacre", "crane"))
    assert c.allows("crane")
    assert not c.allows("nacre")      # letters in the same spots as the yellows
    assert not c.allows("plumb")      # missing required letters


def test_grey_letter_excluded():
    c = rules_after(("plumb", "crane"))
    assert c.allows("crane") and not c.allows("plumb") and not c.allows("blimp")


def test_grey_with_green_copy_caps_the_count():
    # THOSE has one E; GEESE's first two E's are grey, so no word with 2+ E's
    c = rules_after(("geese", "those"))
    assert c.allows("those")
    assert not c.allows("theme")


def test_repeated_letter_yellow_needs_two_copies():
    # ABBEY has two B's, KEBAB shows one green/yellow pair -> need at least 2 B's
    c = rules_after(("kebab", "abbey"))
    assert c.allows("abbey")
    assert not c.allows("alibi" ) and not c.allows("above")


def test_empty_history_keeps_everything():
    assert filter_candidates(["crane", "slate"], []) == ["crane", "slate"]


def test_filter_agrees_with_feedback_definition():
    """A word is consistent iff it would have produced the same colours.
    Checked over random guesses/answers, including repeated-letter words."""
    answers, allowed = load_english()
    rng = random.Random(0)
    for _ in range(60):
        answer = rng.choice(answers)
        history = []
        rules = Constraints()
        for _ in range(3):
            g = rng.choice(allowed)
            p = feedback(g, answer)
            history.append((g, p))
            rules.update(g, p)
        by_rules = set(rules.filter(answers))
        by_definition = {w for w in answers if all(feedback(g, w) == p for g, p in history)}
        assert by_rules == by_definition
        assert answer in by_rules
