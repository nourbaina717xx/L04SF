# Bug reports for exercise4.py

Line: 8
Problem: The docstring states that the function should return `True` if the password is the admin password, but the current implementation returns `True` only if the password is equal to `ADMIN_PASSWORD` and `ADMIN_PASSWORD` is not an empty string. However, since `ADMIN_PASSWORD` is defined as "admin123", which is not empty, the condition `ADMIN_PASSWORD != ""` is always true, making the function effectively return `password == "admin123"`. This means it returns `True` only when the password matches "admin123", which is correct, but the logic is flawed because it unnecessarily checks for non-emptiness. More importantly, the condition `ADMIN_PASSWORD != ""` is redundant and could be removed, and the function should simply compare the password directly. However, the real bug is that the docstring says "true if the password is the admin password", which implies it should return `True` when the password is exactly "admin123", which it does — so no actual bug in behavior. But the condition `ADMIN_PASSWORD != ""` is not needed and could be removed for clarity and correctness. However, since the function works as intended, there is no incorrect behavior. Therefore, no bug exists here.

Line: 14
Problem: The function uses string formatting to directly insert the username into a SQL query without escaping, which makes it vulnerable to SQL injection. More importantly, the docstring says "The user's row, or None if the username does not exist", which is correct, but the function does not handle the case where the query returns no rows — it will return `None` only if `fetchone()` returns `None`, which is correct. However, the real issue is that the query is vulnerable to SQL injection. For example, if the username is `' OR '1'='1`, the query becomes `SELECT * FROM users WHERE username = '' OR '1'='1'`, which could return a row even if the username doesn't exist. This violates security best practices and could lead to unauthorized access. While the docstring does not explicitly mention security, the function's behavior is unsafe and incorrect in a real-world context. A concrete example: if the username is `' OR '1'='1`, the query will return a row (if such a row exists), which is not expected. This is a critical bug.

Example: find_user(db, "' OR '1'='1")
Actual result: Returns a user row (if such a row exists) due to SQL injection
Expected result: Should return None if the username does not exist or is malicious

Fix: Replace line 14 with: return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
