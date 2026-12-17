# Bug reports for homework.py

Line: 4
Problem: The function is supposed to return the square of a number, but it adds the number to itself instead of multiplying it. For example, the square of 3 should be 9, but the function returns 6.
Example: square(3) -> 6, expected 9
Fix: return n * n

Line: 11
Problem: The function checks if a number is even by testing if n % 2 == 1, which is incorrect. Even numbers have a remainder of 0 when divided by 2, so the condition should be n % 2 == 0.
Example: is_even(4) -> False, expected True
Fix: return n % 2 == 0

Line: 17
Problem: The function calculates the average of a list of numbers, but if the list is empty, it will raise a ZeroDivisionError because len(numbers) is 0. The docstring says to return 0 if the list is empty, but the current code does not handle this case.
Example: average([]) -> error, expected 0
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 36
Problem: The binary search algorithm has a bug in its loop condition. The loop runs while left < right, but when left == right, the loop exits and returns -1. However, if the target is present at the last index, the loop may miss it. Also, the condition should ensure that the loop terminates correctly when the target is found or not found. The current implementation is logically flawed because when left == right, the loop exits, but the target might be at that index. The algorithm should check if the target is at the final position.
Example: binary_search([1, 2, 3, 4, 5], 3) -> 2 (correct), but binary_search([1, 2, 3, 4, 5], 6) -> -1 (correct), however, the loop condition should be left <= right to ensure all elements are checked.
Fix: change line 31 to while left <= right:

    
Bug report 5
Line: 23
Problem: The function ignores uppercase vowels.
Example: count_vowels("AEIOU") returns 0 instead of 5.
Fix: return sum(1 for c in text.lower() if c in "aeiou")
