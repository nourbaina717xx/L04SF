# Bug reports for exercise2.py

Line: 3
Problem: The docstring states "True if the grade is 5 or more", which means grades >= 5. However, the function uses `grade > 5`, which excludes 5. This is a logical error because 5 should be considered "passing" according to the docstring.  
Example: is_passing(5) returns False (actual), but should return True (expected)  
Fix: return grade >= 5

Line: 13
Problem: The function is supposed to clamp `x` to the range [low, high], but the current implementation uses `max(low, min(x, low))`, which simplifies to `low` regardless of `x`. This is incorrect because `min(x, low)` will always be `low` or less, and then `max(low, ...)` will always return `low`. The correct behavior should be `max(low, min(x, high))`.  
Example: clamp(10, 5, 15) returns 5 (actual), but should return 10 (expected)  
Fix: return max(low, min(x, high))
