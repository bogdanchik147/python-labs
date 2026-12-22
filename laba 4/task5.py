import pytest


def group_by_length(words):
    result = {}
    for word in words:
        length = len(word)
        if length not in result:
            result[length] = []
        result[length].append(word)
    return result


class TestGroupByLength:
    def test_different_lengths(self):
        assert group_by_length(["a", "bb", "ccc", "dd"]) == {
            1: ["a"], 2: ["bb", "dd"], 3: ["ccc"]}

    def test_same_length(self):
        assert group_by_length(["aa", "bb", "cc"]) == {2: ["aa", "bb", "cc"]}

    def test_empty_list(self):
        assert group_by_length([]) == {}

    def test_empty_strings(self):
        assert group_by_length(["", "a", ""]) == {0: ["", ""], 1: ["a"]}

    def test_order_preserved(self):
        assert group_by_length(["ccc", "a", "bb", "dd"]) == {
            3: ["ccc"], 1: ["a"], 2: ["bb", "dd"]}


if __name__ == "__main__":
    pytest.main([__file__, "-v"])