import pytest
from calculator import Calculator


class TestCalculator:
    @pytest.fixture
    def calculator(self):
        return Calculator()

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (2, 3, 5),
            (-1, 1, 0),
            (0, 0, 0),
            (3.5, 2.5, 6.0),
            (-10, -5, -15),
            (100, -50, 50),
        ],
    )
    def test_add(self, calculator, a, b, expected):
        assert calculator.add(a, b) == expected

    @pytest.mark.parametrize(
        "a, b, expected",
        [(10, 2, 5.0), (5, 2, 2.5), (-9, 3, -3.0), (0, 5, 0.0), (7.5, 2.5, 3.0)],
    )
    def test_divide_valid(self, calculator, a, b, expected):
        assert calculator.divide(a, b) == expected

    def test_divide_by_zero(self, calculator):
        with pytest.raises(Exception) as exc_info:
            calculator.divide(10, 0)
        assert isinstance(exc_info.value, ZeroDivisionError)

    @pytest.mark.parametrize(
        "number, expected",
        [
            (2, True),
            (3, True),
            (4, False),
            (1, False),
            (0, False),
            (-5, False),
            (17, True),
            (100, False),
            (97, True),
            (25, False),
            (9973, True),
        ],
    )
    def test_is_prime_number(self, calculator, number, expected):
        assert calculator.is_prime_number(number) == expected
