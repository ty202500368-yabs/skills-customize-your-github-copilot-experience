# 📘 Assignment: Debugging and Unit Testing Python

## 🎯 Objective

Practice finding and fixing bugs in Python code by reading error messages, handling invalid input, and writing tests with `pytest`.

## 📝 Tasks

### 🛠️ Trace and Fix a Calculation

#### Description
Open `starter_code.py` and run it to locate the first bug. Use the traceback to determine why the average calculation produces unexpected results.

#### Requirements
Completed program should:

- Return the correct floating-point average for a non-empty list of numbers.
- Raise `ValueError` with a helpful message when the list is empty.
- Import and call `average()` successfully.
- Example:
  ```python
  average([80, 90, 100])  # 90.0
  ```

### 🛠️ Handle Invalid Input

#### Description
Fix the `divide()` and `celsius_to_fahrenheit()` functions so they validate values and return the correct results.

#### Requirements
Completed program should:

- Raise `ValueError` with a clear message when dividing by zero.
- Convert Celsius temperatures using the correct formula.
- Example:
  ```python
  divide(10, 2)       # 5.0
  celsius_to_fahrenheit(100)  # 212.0
  ```

### 🛠️ Write Unit Tests

#### Description
Open `test_starter_code.py` and add tests that verify the grading function at each letter-grade boundary.

#### Requirements
Completed program should:

- Test scores near each boundary, such as `95`, `89`, `79`, `69`, and `59`.
- Verify the expected grade is `A`, `B`, `C`, `D`, or `F`.
- Use `pytest.mark.parametrize` or a loop for the boundary tests.
- Keep tests separate from the functions they test.

### 🛠️ Run and Pass the Test Suite

#### Description
Fix `grade_score()` and run the complete test suite with `pytest`.

#### Requirements
Completed program should:

- Print each failing test and use the assertion output to locate the bug.
- Return `A` for 90-100, `B` for 80-89, `C` for 70-79, `D` for 60-69, and `F` for below 60.
- Pass all tests in `test_starter_code.py` with no failures.
- Stretch: Add one test for an out-of-range score such as `-1` or `101`.
