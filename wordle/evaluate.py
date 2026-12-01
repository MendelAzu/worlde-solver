"""Play solvers against the environment and collect the proposal's metrics."""

import time
from collections import Counter
from dataclasses import dataclass, field

from wordle.game import WordleGame


@dataclass
class Results:
    guesses_per_word: dict = field(default_factory=dict)  # answer -> guesses used (None = failed)
    seconds_per_guess: float = 0.0

    @property
    def solved(self):
        return [n for n in self.guesses_per_word.values() if n is not None]

    @property
    def failures(self):
        return [w for w, n in self.guesses_per_word.items() if n is None]

    @property
    def average_guesses(self) -> float:
        return sum(self.solved) / len(self.solved) if self.solved else float("nan")

    def distribution(self, max_guesses: int = 6) -> dict:
        counts = Counter(self.solved)
        return {k: counts.get(k, 0) for k in range(1, max_guesses + 1)}


def play_game(solver, answer: str, allowed, max_guesses: int = 6):
    """Play one game. Returns (guesses used or None if lost, number of guesses made, seconds)."""
    solver.reset()
    game = WordleGame(answer, allowed, max_guesses)
    elapsed = 0.0
    while not game.is_over():
        t = time.perf_counter()
        guess = solver.next_guess()
        elapsed += time.perf_counter() - t
        solver.update(guess, game.guess(guess))
    made = len(game.history)
    return (made if game.is_won() else None), made, elapsed


def evaluate(solver, answers, allowed, max_guesses: int = 6) -> Results:
    """Play one game for every answer in the list."""
    res = Results()
    total_time, total_guesses = 0.0, 0
    for answer in answers:
        used, made, elapsed = play_game(solver, answer, allowed, max_guesses)
        res.guesses_per_word[answer] = used
        total_time += elapsed
        total_guesses += made
    res.seconds_per_guess = total_time / total_guesses if total_guesses else 0.0
    return res
