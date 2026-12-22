import pytest


def is_pangram(s: str) -> bool:
    letters = set(ch for ch in s.lower() if ch.isalpha())
    return len(letters) == 26


class TestIsPangram:
    def test_classic_pangram(self):
        assert is_pangram("The quick brown fox jumps over the lazy dog") is True

    def test_second_pangram(self):
        assert is_pangram("Pack my box with five dozen liquor jugs!") is True

    def test_missing_one_letter(self):
        assert is_pangram("The quick brown fox jumps over the lay dog") is False

    def test_missing_two_letters(self):
        assert is_pangram("abcdefghijklmnop") is False

    def test_empty_string(self):
        assert is_pangram("") is False

    def test_with_digits_and_punctuation(self):
        assert is_pangram("The quick brown fox, jumps over 2 lazy dogs!!!") is True

    def test_uppercase(self):
        assert is_pangram("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG") is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])