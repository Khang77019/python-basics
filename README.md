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
## Lesson 2.3: Logical Operators

### 1. lesson_2_3_a.py - Logical Operations

Practice five logical operations:

- AND: `p and q`
- OR: `p or q`
- Implication: `not p or q`
- Biconditional: `p == q`
- XOR: `p != q`

The program accepts `co` or `khong` and converts
the input into Boolean values.

Invalid inputs are rejected.

### 2. lesson_2_3_b.py - Free Shipping

A customer receives free shipping when:

- The customer is a member AND the order total
  is at least 300,000 VND.

OR

- The order total is at least 1,000,000 VND.

The program validates membership input and
checks whether the order total is a valid integer.

### 3. De Morgan's Second Law

Truth table proof:

`not (p or q) == (not p and not q)`

Both expressions produce identical results
for all four possible combinations of p and q.

Each exercise is a short command-line program. The focus is on understanding the basics: variables, data types, operators, conditions, loops and input validation.

| `lesson_3_1_a.py` | `while` loop | Asks for a quantity from 1 to 1000 until the input is valid, then prints how many attempts it took. |
| `lesson_3_1_b.py` | `while` loop with a stop word | Reads item prices until the user types `xong`, ignores invalid prices, then prints the number of items and the total. |
| `lesson_3_1_c.py` | Loops and binary numbers | Converts a number from 0 to 255 into an 8-bit binary string using `//` and `%`. |
| `lesson_3_2_a.py` | `for` loop and `range()` | Prints the multiplication table (1 to 10) of a number from 1 to 12. |
| `lesson_3_2_b.py` | `for` loop, `range()` with a step | Sums 1 to N with a loop, checks it against the formula N(N+1)/2, and sums the even numbers up to N. |
| `lesson_3_2_c.py` | `for` loop over a string | Reads a binary string, counts the 1 bits and converts it to a decimal number with a loop. |

| `lesson_3_3_a.py` | Sets | Builds the multiples of 3 and 5 up to 30 as sets, prints their union, intersection, differences and complement, then checks the inclusion-exclusion rule and De Morgan's law. |
| `lesson_3_3_b.py` | Sets in a business example | Uses set operations on customer groups to find who bought which products, who bought nothing, and the Jaccard similarity of two groups. |

| File | Topic | What it does |
|---|---|---|
| `lesson_2_1.py` | Variables and data types | Prints five variables with their types, then joins strings and adds numbers. |
| `lesson_2_2_a.py` | Floor division and modulo | Splits a number of boxes across trucks. |
| `lesson_2_2_b.py` | Integer arithmetic | Calculates a discount using integers only. |
| `lesson_2_3_a.py` | Propositional logic | Reads two yes/no answers and prints AND, OR, implication, biconditional and XOR. |
| `lesson_2_3_b.py` | Combined conditions | Decides whether an order gets free shipping. |
| `cash_register.py` | Basic arithmetic and conditions | Reads an item, quantity and money given, then prints the total and the change. |
| `lesson_3_1_a.py` | `while` loop | Asks for a quantity from 1 to 1000 until the input is valid. |
| `lesson_3_1_b.py` | `while` loop with a stop word | Reads item prices until `xong`, then prints the count and total. |
| `lesson_3_1_c.py` | Loops and binary numbers | Converts a number from 0 to 255 into 8 binary digits. |
| `lesson_3_2_a.py` | `for` loop and `range()` | Prints the multiplication table of a number. |
| `lesson_3_2_b.py` | `range()` with a step | Sums 1 to N and checks the formula N(N+1)/2. |
| `lesson_3_2_c.py` | `for` loop over a string | Counts 1 bits and converts a binary string to decimal. |
| `lesson_3_3_a.py` | Sets | Builds multiples of 3 and 5 as sets and applies set operations. |
| `lesson_3_3_b.py` | Sets in a business example | Finds customers by product using set operations. |
| `lesson_4_1_a.py` | Functions | Validates input with functions and computes a line total. |
| `lesson_4_1_b.py` | Functions calling functions | Computes discount, shipping fee and total to pay, checked with `assert`. |
| `lesson_4_1_c.py` | Debugging functions | Three buggy functions, each fixed and verified with `assert`. |
| `lesson_4_2_a.py` | Default parameters and multiple return values | Splits boxes and counts banknotes for change, using `main()`. |
| `lesson_4_2_b.py` | Keyword arguments and `main()` | Computes the price per box and the total after discount. |
| `lesson_4_2_c.py` | Debugging function definitions | Fixes three common function errors, each verified with `assert`. |
