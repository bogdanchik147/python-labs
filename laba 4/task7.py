import pytest


def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in "!@#$%^&*()-_=+[]{}|;:'\",.<>/?`~" for ch in password)
    return has_upper and has_lower and has_digit and has_special


class TestIsStrongPassword:
    def test_valid_password(self):
        assert is_strong_password("Strong123!") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_digit(self):
        assert is_strong_password("Password!") is False

    def test_no_upper(self):
        assert is_strong_password("password123!") is False

    def test_no_lower(self):
        assert is_strong_password("PASSWORD123!") is False

    def test_no_special(self):
        assert is_strong_password("Password123") is False

    def test_empty(self):
        assert is_strong_password("") is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])