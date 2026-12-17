# Bug reports for exercise3.py

Line: 3
Problem: The function claims that an empty list has an average of 0, but when the list is empty, `len(numbers)` is 0, which causes a division by zero error. The docstring specifies the average should be 0 for an empty list, but the current implementation fails due to division by zero.
Example: average([]) returns ZeroDivisionError, but the expected result is 0.
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: The function states that if the text is empty, it should return an empty string. However, `text.split()[0]` on an empty string results in `split()` returning an empty list, and accessing index 0 raises an IndexError. The docstring requires returning "" for empty input.
Example: first_word("") returns IndexError, but the expected result is "".
Fix: return text.split()[0] if text.strip() else ""

Line: 13
Problem: The docstring specifies that if total is 0, the result is 0. However, the current implementation divides by total, which causes a division by zero when total is 0.
Example: percent(5, 0) raises ZeroDivisionError, but the expected result is 0.
Fix: return part / total * 100 if total != 0 else 0
