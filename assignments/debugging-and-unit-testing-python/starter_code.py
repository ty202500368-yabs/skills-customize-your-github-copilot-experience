def average(numbers):
    # TODO: Return a floating-point average.
    # BUG: Integer division can lose precision.
    return sum(numbers) // len(numbers)


def divide(numerator, denominator):
    # TODO: Raise ValueError instead of allowing invalid division.
    return numerator / denominator


def celsius_to_fahrenheit(celsius):
    # TODO: Fix the temperature conversion formula.
    return celsius * 2 + 30


def grade_score(score):
    # TODO: Fix the grade boundaries and test every boundary.
    if score >= 90:
        return "A"
    if score >= 89:
        return "B"
    if score >= 79:
        return "C"
    if score >= 69:
        return "D"
    return "F"
