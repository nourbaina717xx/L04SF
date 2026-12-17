# Bug reports for exercise1.py

## Bug report 1
Line: 3
Problem: The function returns True for odd numbers instead of even numbers.
Example: is_even(4) returns False instead of True.
Fix: return n % 2 == 0

## Bug report 2
Line: 13
Problem: The function adds 2 instead of multiplying by 2.
Example: double(5) returns 7 instead of 10.
Fix: return n * 2

## Bug report 3
Line: 8
Problem: The function adds width and height instead of multiplying them.
Example: rectangle_area(5, 3) returns 8 instead of 15.
Fix: return width * height
