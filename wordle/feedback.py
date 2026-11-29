"""Wordle feedback: the colour pattern a guess gets against the hidde answer"""

from collections import Counter

#Global variables
GREY = 0
YELLOW = 1
GREEN = 2 

def feedback(guess: str, answer: str): 
    """ Return one colour per letter of guess,
    
    Pass 1 mark greens. Pass 2 marks yellows left to right, where each yellow
    uses up one unsused copy of that letter in the answer. 
    """

    if len(guess) != len(answer):
        raise ValueError("guess and answer must be the same length")

    pattern = [GREY] * len(guess)
    unused = Counter()  #answer letters not matched by a green

    # Pass 1: greens
    for i in range(len(guess)):
        if guess[i] == answer[i]:
            pattern[i] = GREEN
        else:
            unused[answer[i]] += 1

    # Pass 2: yellows
    for i in range(len(guess)):
        # if the letter wasnt already marked green and the answer uses this letter
        if pattern[i] != GREEN and unused[guess[i]] > 0:
            pattern[i] = YELLOW
            unused[guess[i]] -= 1 #use the current letter

    return tuple(pattern)

def pattern_to_str(pattern: tuple[int, ...]):
    """Turn the numbered tuple of colour indicators into printable form"""
    return "".join({GREY: ".", YELLOW: "Y", GREEN: "G"}[p] for p in pattern)

