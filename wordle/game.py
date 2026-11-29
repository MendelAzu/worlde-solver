"""This the file that includes a wordle game"""

from wordle.feedback import feedback

class WordleGame: 
    """Tracks one game: the hidden answer, the guesses so far and win or loss"""

    def __init__(self, answer:str, allowed_guesses, max_guesses: int = 6):
        self.answer = answer
        self.allowed = set(allowed_guesses) | {answer} #set = fast lookup 
        self.max_guesses = max_guesses
        self.history: list[tuple[str, tuple[int, ...]]] = [] #(guess, pattern)

    def guess(self, word:str):
        """Submit a guess and return the colour feedback"""
        if self.is_over():
            raise RuntimeError("the game is already over")
        word = word.strip().lower()
        #a invalide word causes an error and doesn't use a guess
        if word not in self.allowed:
            raise ValueError(f"{word} is not is the word list")
        #get the colour feedback for the guess
        pattern = feedback(word, self.answer)
        #add the guessed word and its returned pattern to the history
        self.history.append((word, pattern))
        return pattern

    def is_won(self):
        #the game is won when theres at least 1 guess and the latest guess is the answer
        return len(self.history) > 0 and self.history[-1][0] == self.answer

    def is_over(self):
        #the game is over if the game is won or use all the guesses
        return self.is_won() or len(self.history) >= self.max_guesses