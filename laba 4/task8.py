
import pytest


def flatten_list(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


class TestFlattenList:
    def test_flat_list(self):
        assert flatten_list([1, 2, 3]) == [1, 2, 3]

    def test_deep_nesting(self):
        assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]

    def test_empty_sublists(self):
        assert flatten_list([1, [], [2, [], [3]], []]) == [1, 2, 3]

    def test_empty_list(self):
        assert flatten_list([]) == []

    def test_strings_and_numbers(self):
        assert flatten_list(["a", [1, ["b", [2.5]]]]) == ["a", 1, "b", 2.5]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
