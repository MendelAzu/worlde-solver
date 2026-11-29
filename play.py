"""Play Wordle in the terminal"""

import random

from wordle.feedback import pattern_to_str
from wordle.game import WordleGame
from wordle.words import load_english

def main():
    answers, allowed = load_english()
    game = WordleGame(random.choice(answers), allowed)
    print("Guess the 5-letter word, G = green, Y = yellow, . = grey")

    while not game.is_over():
        prompt = f"Guess {len(game.history) + 1}/{game.max_guesses}: "
        try: 
            pattern = game.guess(input(prompt))
        except ValueError as error:
            print(error)
            continue
        print(" " * len(prompt) + pattern_to_str(pattern))

    if game.is_won():
        print(f"Solved in {len(game.history)}!")
    else:
        print(f"Out of guesses. The word was {game.answer.upper()}.")

if __name__ == "__main__":
    main()