# Bug reports for exercise1.py

Line: 3
Problem: The docstring says the function should return `True` for even numbers, but the condition `n % 2 == 1` checks for odd numbers, which will return `True` for odd numbers and `False` for even numbers. This is the opposite of what is expected.
Example: is_even(4) returns False, but it should return True according to the docstring.
Fix: return n % 2 == 0

Line: 8
Problem: The docstring states that the function computes the "area of a rectangle," which should be width times height. However, the function incorrectly returns the sum of width and height.
Example: rectangle_area(5, 3) returns 8, but the expected area is 15.
Fix: return width * height

Line: 13
Problem: The docstring says the function returns "twice the number n," meaning 2n. However, the function adds 2 to n, which is incorrect.
Example: double(5) returns 7, but it should return 10.
Fix: return n * 2
