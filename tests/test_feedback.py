import pytest 

from wordle.feedback import feedback, pattern_to_str

def fb(guess, answer):
    """Helper so tests read as 'GY..G' strings."""
    return pattern_to_str(feedback(guess, answer))

def test_all_correct():
    assert fb("crane", "crane") == "GGGGG"


def test_all_wrong():
    assert fb("plumb", "crane") == "....."


def test_simple_yellows():
    assert fb("nacre", "crane") == "YYYYG"

#----------------- Repeated letters -----------------

def test_extra_copies_grey_when_answer_has_one_used_by_green():
    # THOSE has one E, used by the green in position 5
    assert fb("geese", "those") == "...GG"


def test_repeated_letter_in_guess_only_one_in_answer():
    # CRANE has one R: it goes to the green, so the other R's are grey
    assert fb("error", "crane") == "YG..."


def test_leftmost_copy_gets_the_yellow():
    # ABIDE has one E: the first E in SPEED gets the yellow
    assert fb("speed", "abide") == "..Y.Y"


def test_repeated_letter_in_both_one_green_one_yellow():
    # ABBEY has two B's: one green (pos 3), one yellow (pos 5)
    assert fb("kebab", "abbey") == ".YGYY"


def test_repeated_letter_in_answer_guess_has_more():
    # SPOOL has one L and two O's; LOLLY has three L's
    assert fb("lolly", "spool") == "YY..."


def test_different_lengths_raise_error():
    with pytest.raises(ValueError):
        feedback("cat", "crane")