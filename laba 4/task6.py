import unittest


def compress_string(s: str) -> str:
    if not s:
        return s
    parts = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            parts.append(s[i - 1] + str(count))
            count = 1
    parts.append(s[-1] + str(count))
    compressed = "".join(parts)
    return compressed if len(compressed) < len(s) else s


class TestCompressString(unittest.TestCase):
    def test_long_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")

    def test_no_repeats(self):
        self.assertEqual(compress_string("abcde"), "abcde")

    def test_single_char(self):
        self.assertEqual(compress_string("a"), "a")

    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")

    def test_compression_not_shorter(self):
        self.assertEqual(compress_string("aabbcc"), "aabbcc")  # a2b2c2 длиннее

    def test_long_run(self):
        self.assertEqual(compress_string("aaaaaaaaaab"), "a10b1")


if __name__ == "__main__":
    unittest.main()