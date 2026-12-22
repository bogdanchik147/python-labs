import unittest


def find_common_elements(list1, list2):
    set2 = set(list2)
    result = []
    for item in list1:
        if item in set2 and item not in result:
            result.append(item)
    return result


class TestFindCommonElements(unittest.TestCase):
    def test_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 3, 4], [3, 4, 5, 6]), [3, 4])

    def test_no_common(self):
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([1, 2], []), [])

    def test_duplicates(self):
        self.assertEqual(find_common_elements([1, 1, 2, 2, 3], [1, 2, 4]), [1, 2])

    def test_order_kept(self):
        self.assertEqual(find_common_elements([5, 3, 1, 2], [1, 2, 3]), [3, 1, 2])


if __name__ == "__main__":
    unittest.main()