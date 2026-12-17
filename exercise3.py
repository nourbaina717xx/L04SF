
def average(numbers):
    """Return the average, or 0 if the list is empty."""
    return sum(numbers) / len(numbers) if numbers else 0


def first_word(text):
    """Return the first word, or an empty string if empty."""
    return text.split()[0] if text.strip() else ""


def percent(part, total):
    """Return the percentage, or 0 if total is zero."""
    return part / total * 100 if total != 0 else 0
