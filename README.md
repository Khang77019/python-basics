# Python Basics

A collection of small practice exercises written while learning Python fundamentals (Year 1, Semester 1 of my self-study path toward AI Engineering).

Each exercise is a short command-line program. The focus is on understanding the basics: variables, data types, operators, conditions and input validation.

## Exercises

| File | Topic | What it does |
|---|---|---|
| `lesson_2_1.py` | Variables and data types | Part A prints five variables of different types (`str`, `int`, `float`, `bool`) with their type names. Part B reads two inputs and shows the difference between joining strings and adding numbers. |
| `lesson_2_2_a.py` | Floor division and modulo | Splits a number of boxes evenly across trucks and prints how many boxes each truck gets and how many are left over. |
| `lesson_2_2_b.py` | Integer arithmetic | Calculates a discount using integers only. Prints the discount amount and the final price. |

## How to run

Requires Python 3. No external libraries are needed.

On Windows (PowerShell), open a terminal in this folder and run:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python lesson_2_1.py
```

To run another exercise, replace the file name, for example:

```
python lesson_2_2_a.py
```

## Examples

**`lesson_2_2_a.py`**

| Boxes | Trucks | Result |
|---|---|---|
| 17 | 5 | 3 boxes per truck, 2 left over |
| 20 | 4 | 5 boxes per truck, 0 left over |
| 10 | 0 | rejected (cannot divide by zero) |
| abc | 5 | rejected (not a number) |

**`lesson_2_2_b.py`**

| Price | Discount % | Discount amount | Final price |
|---|---|---|---|
| 15500 | 10 | 1550 | 13950 |
| 15333 | 10 | 1533 | 13800 |
| 500 | 101 | rejected (percentage must be between 0 and 100) | |

## Design notes and limitations

- **Input validation:** inputs are checked with `isdigit()` before converting to `int`, so letters, empty input, negative numbers and decimals are rejected instead of crashing the program.
- **Spaces are not accepted:** an input like `" 25 "` is rejected because spaces are not digits. A future improvement is to clean the input with `.strip()` first.
- **Integer money:** prices are stored as integers (Vietnamese dong has no smaller unit), which avoids floating-point errors such as `0.1 + 0.2 = 0.30000000000000004`.
- **Rounding:** floor division (`//`) drops the fractional part, so the discount amount is rounded down.