import unittest


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


class TestIsPrime(unittest.TestCase):
    def test_negative_and_small(self):
        self.assertFalse(is_prime(-5))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_composite(self):
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(100))
        self.assertFalse(is_prime(91))  # 7 * 13

    def test_prime(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(13))

    def test_big_prime(self):
        self.assertTrue(is_prime(104729))

    def test_big_composite(self):
        self.assertFalse(is_prime(104730))


if __name__ == "__main__":
    unittest.main()