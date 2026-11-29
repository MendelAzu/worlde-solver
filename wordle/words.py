"""Loading and cleaning word list"""

import unicodedata #this is for removing accents 
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def normalize(word: str): 
    """Lowercase, trim whitespace and remove accents: 'Été' -> 'ete'."""
    # NFD (Normal Form Decomposed) turns character with accents into their base character 
    decomposed = unicodedata.normalize("NFD", word.strip().lower())
    chars = [] 
    for c in decomposed: 
        # checks if each character is not a Mark (M), nonspacing (n)
        # checks if each character doesn't have an accent then adds to chars
        if unicodedata.category(c) != "Mn":
            chars.append(c)

    result = "".join(chars)
    return result

def load_words(path, length: int = 5): 
    """Reads one word per line and keeps the ones with no accents and 
    that fit the length requirement
    """

    words = []
    seen = set() # use a set because it doesn't allow duplicates 
    with open(path, encoding="utf-8") as f:
        for line in f:
            #clean the words 
            word = normalize(line)
            if len(word) == length and word.isalpha() and word not in seen:
                seen.add(word)
                words.append(word)
    return words

def load_english():
    """Return (answers, allowed_guesses). Every answer is also an allowed guess."""
    answers = load_words(DATA_DIR / "en" / "answers.txt")
    answer_set = set(answers)
    extra = []
    for w in load_words(DATA_DIR / "en" / "allowed.txt"):
        if w not in answer_set:
            extra.append(w)
    return answers, answers + extra
