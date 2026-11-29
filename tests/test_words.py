"""This file is used to check if the words get properly loaded and cleaned"""
from wordle.words import load_english, load_words, normalize


def test_normalize_lowercases_and_strips():
    assert normalize("  CRANE\n") == "crane"


def test_normalize_removes_accents():
    assert normalize("Été") == "ete"
    assert normalize("garçon") == "garcon"

#tmp_path is a pytest feature taht gives each test a temporary folder. 
#this is used so the tests don't depen on the real data
def test_load_words_filters_and_removes_duplicates(tmp_path):
    f = tmp_path / "words.txt"
    f.write_text("Crane\nslate\nhi\ncrane\nab-cd\nplanet\n", encoding="utf-8")
    assert load_words(f) == ["crane", "slate"]


def test_english_lists_loaded():
    answers, allowed = load_english()
    assert len(answers) == 2309
    assert set(answers) <= set(allowed)  # every answer is an allowed guess