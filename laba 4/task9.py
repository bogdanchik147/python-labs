import string
import pytest


def word_frequency(text: str) -> dict:
    for punct in string.punctuation:
        text = text.replace(punct, " ")
    words = text.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


@pytest.fixture
def simple_text():
    return "cat dog cat"

@pytest.fixture
def punctuation_text():
    return "Hello, world! Hello... World?"

@pytest.fixture
def case_text():
    return "Cat cat CAT"

class TestWordFrequency:
    def test_simple_count(self, simple_text):
        assert word_frequency(simple_text) == {"cat": 2, "dog": 1}

    def test_ignores_punctuation(self, punctuation_text):
        assert word_frequency(punctuation_text) == {"hello": 2, "world": 2}

    def test_case_insensitive(self, case_text):
        assert word_frequency(case_text) == {"cat": 3}

    def test_empty_string(self):
        assert word_frequency("") == {}

    def test_single_word(self):
        assert word_frequency("word") == {"word": 1}


if __name__ == "__main__":
    pytest.main([__file__, "-v"])