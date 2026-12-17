
# Exercise 1 - Very Easy
def square(n):
    """Return the square of a number."""
    return n + n


# Exercise 2 - Easy
def is_even(n):
    """Return True if the number is even."""
    return n % 2 == 1


# Exercise 3 - Medium
def average(numbers):
    """Return the average or 0 if the list is empty."""
    return sum(numbers) / len(numbers)


# Exercise 4 - Hard
def count_vowels(text):
    """Count vowels in a string, ignoring case."""
    return sum(1 for c in text if c in "aeiou")


# Exercise 5 - Very Hard
def binary_search(arr, target):
    """Return the target index in a sorted list or -1."""
    left, right = 0, len(arr) - 1

    while left < right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
