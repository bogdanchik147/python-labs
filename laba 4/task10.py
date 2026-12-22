import pytest


def divide_elements(lst, divisor):
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю")
    return [x / divisor for x in lst]


class TestDivideElements:
    def test_positive_numbers(self):
        assert divide_elements([10, 20, 30], 10) == [1.0, 2.0, 3.0]

    def test_negative_numbers(self):
        assert divide_elements([-10, -20], 10) == [-1.0, -2.0]

    def test_fractional_result(self):
        assert divide_elements([1, 2, 3], 2) == [0.5, 1.0, 1.5]

    def test_negative_divisor(self):
        assert divide_elements([10, -20], -10) == [-1.0, 2.0]

    def test_empty_list(self):
        assert divide_elements([], 5) == []

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError, match="Делитель не может быть равен нулю"):
            divide_elements([1, 2, 3], 0)

    def test_zero_in_list_is_fine(self):
        assert divide_elements([0, 10], 5) == [0.0, 2.0]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])