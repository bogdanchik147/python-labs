import unittest


def count_vowels(s: str) -> int:
    vowels = "aeiouyаеёиоуыэюяAEIOUYАЕЁИОУЫЭЮЯ"
    return sum(1 for ch in s if ch in vowels)


class TestCountVowels(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("Hello World"), 3)

    def test_digits_and_symbols(self):
        self.assertEqual(count_vowels("a1!E2?"), 2)

    def test_russian(self):
        self.assertEqual(count_vowels("Привет, мир!"), 3)

    def test_all_vowels(self):
        self.assertEqual(count_vowels("aeiou"), 5)


if __name__ == "__main__":
    unittest.main()