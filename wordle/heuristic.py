"""Heuristic baseline: a greedy solver that guesses the word whose letters are
most common among all answers that are still possible."""

from collections import Counter

from wordle.filter import Constraints


def letter_frequencies(words) -> Counter:
    """For each letter, the number of words that contain it (once per word)."""
    freq = Counter()
    for w in words:
        freq.update(set(w))
    return freq


def score(word: str, freq: Counter) -> int:
    """Sum of the frequencies of the word's distinct letters, so a repeated
    letter is not counted twice"""
    return sum(freq[c] for c in set(word))


class HeuristicSolver:
    """Greedy baseline: filter the candidates, then guess the word whose letters
    are most common among them.

    guess_pool="candidates" (default) only guesses possible answers;
    "allowed" considers every allowed guess. Ties go to list order.
    """

    def __init__(self, answers, allowed=None, guess_pool: str = "candidates"):
        if guess_pool not in ("candidates", "allowed"):
            raise ValueError("guess_pool must be 'candidates' or 'allowed'")
        self.answers = list(answers)
        self.allowed = list(allowed) if allowed is not None else self.answers
        self.guess_pool = guess_pool
        self.reset()

    def reset(self) -> None:
        """Start a new game."""
        self.candidates = list(self.answers)
        self.rules = Constraints(len(self.answers[0]))

    def update(self, guess: str, pattern) -> None:
        """Learn from the feedback and drop words that are no longer possible."""
        self.rules.update(guess, pattern)
        self.candidates = self.rules.filter(self.candidates)

    def next_guess(self) -> str:
        if not self.candidates:
            raise RuntimeError("no candidates left: feedback was inconsistent")
        if len(self.candidates) <= 2:
            return self.candidates[0]  # a coin flip anyway, so go for the win
        freq = letter_frequencies(self.candidates)
        pool = self.candidates if self.guess_pool == "candidates" else self.allowed
        best, best_score = None, -1
        for w in pool:
            s = score(w, freq)
            # strict > keeps the first word on ties (answers come first in the allowed list)
            if s > best_score:
                best, best_score = w, s
        return best
