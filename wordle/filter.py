"""Rule-based filtering: each guess's colours become rules that prune the candidates

green  -> letter is in the right place
yellow -> letter is in the word, but not in the right place
grey   -> letter is not in the word
"""

from collections import Counter

from wordle.feedback import GREEN, GREY


class Constraints:
    """All the rules learned so far from the feedback of a game."""

    def __init__(self, length: int = 5):
        self.length = length
        self.green: dict[int, str] = {}                      # position -> letter
        self.not_at = [set() for _ in range(length)]         # position -> banned letters
        self.min_count: dict[str, int] = {}                  # letter -> at least this many
        self.max_count: dict[str, int] = {}                  # letter -> at most this many

    def update(self, guess: str, pattern) -> None:
        """Add the rules from one guess and its colour pattern."""
        if len(guess) != self.length or len(pattern) != self.length:
            raise ValueError("guess and pattern must match the word length")

        coloured = Counter()   # copies of each letter marked green or yellow
        has_grey = set()       # letters that got at least one grey

        for i, (letter, colour) in enumerate(zip(guess, pattern)):
            if colour == GREEN:
                self.green[i] = letter
                coloured[letter] += 1
            elif colour == GREY:
                has_grey.add(letter)
                self.not_at[i].add(letter)
            else:  # yellow
                self.not_at[i].add(letter)
                coloured[letter] += 1

        for letter, n in coloured.items():
            self.min_count[letter] = max(self.min_count.get(letter, 0), n)
        # A grey copy means the answer has no more copies than the coloured ones
        # (this is 0 for a letter that is only ever grey).
        for letter in has_grey:
            n = coloured[letter]
            self.max_count[letter] = min(self.max_count.get(letter, self.length), n)

    def allows(self, word: str) -> bool:
        """True if the word breaks none of the rules."""
        if len(word) != self.length:
            return False
        for i, letter in self.green.items():
            if word[i] != letter:
                return False
        for i, banned in enumerate(self.not_at):
            if word[i] in banned:
                return False
        counts = Counter(word)
        for letter, n in self.min_count.items():
            if counts[letter] < n:
                return False
        for letter, n in self.max_count.items():
            if counts[letter] > n:
                return False
        return True

    def filter(self, words):
        """Return the words (in their original order) that the rules allow."""
        return [w for w in words if self.allows(w)]


def filter_candidates(words, history):
    """Filter words by a whole game history of (guess, pattern) pairs."""
    words = list(words)
    if not history:
        return words
    rules = Constraints(len(history[0][0]))
    for guess, pattern in history:
        rules.update(guess, pattern)
    return rules.filter(words)
