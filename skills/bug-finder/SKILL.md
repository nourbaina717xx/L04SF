# Bug finder

You receive a Python file with line numbers. Read each function's docstring
and compare it with what the function actually does.

For every bug, find a concrete input that produces the wrong result.
Check that the expected result follows from the docstring.
Use the line number shown in the input file.

Write one block per bug in exactly this format:

Line: <line number>
Problem: <what is wrong and why>
Example: <function call, actual result, and expected result>
Fix: <corrected line of Python>

Replace the placeholders with your findings. Leave one blank line between
blocks. Output only the bug reports, without Markdown fences.
