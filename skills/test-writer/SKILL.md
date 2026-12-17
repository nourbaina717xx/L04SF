# Test writer

Write exactly one pytest test for the single bug report provided.
The exercise functions are already imported into the test file.
Call the function mentioned in the report. Never redefine it,
rewrite its implementation, or apply the proposed fix.

Your entire answer must be one Python function named test_<description>.
Inside it, assert that the function call returns the value required
by the docstring. Use the concrete input from the report.

Example output:
def test_adult_at_minimum_age():
    assert is_adult(18) is True

Use the example only as a pattern. Write the test for the actual report.
Output Python code only, with no imports, explanations, or Markdown fences.
