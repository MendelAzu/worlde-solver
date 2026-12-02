from wordle.entropy import EntropySolver, load_pattern_matrix
from wordle.evaluate import evaluate
from wordle.heuristic import HeuristicSolver
from wordle.words import load_english

answers, allowed = load_english()
patterns = load_pattern_matrix(allowed, answers, "data/en/patterns.npy")

for name, solver in [("Heuristic", HeuristicSolver(answers, allowed)),
                     ("Entropy", EntropySolver(answers, allowed, patterns=patterns))]:
    r = evaluate(solver, answers, allowed)
    print(f"{name}: avg {r.average_guesses:.3f}, failures {len(r.failures)}, "
          f"{r.seconds_per_guess * 1000:.1f} ms/guess, {r.distribution()}")