import pytest

from starter_code import average, celsius_to_fahrenheit, divide, grade_score


def test_average():
    assert average([80, 90, 100]) == 90.0


def test_average_rejects_empty_list():
    with pytest.raises(ValueError, match="cannot be empty"):
        average([])


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="zero"):
        divide(10, 0)


@pytest.mark.parametrize(
    ("celsius", "fahrenheit"),
    [
        (0, 32),
        (100, 212),
    ],
)
def test_celsius_to_fahrenheit(celsius, fahrenheit):
    assert celsius_to_fahrenheit(celsius) == fahrenheit


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (95, "A"),
        (89, "B"),
        (85, "B"),
        (79, "C"),
        (75, "C"),
        (69, "D"),
        (65, "D"),
        (59, "F"),
    ],
)
def test_grade_score(score, expected):
    assert grade_score(score) == expected
