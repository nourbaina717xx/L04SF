from homework import square, is_even, average, count_vowels, binary_search


def test_square():
    assert square(3) == 9


def test_is_even():
    assert is_even(4) is True


def test_average():
    assert average([]) == 0


def test_count_vowels():
    assert count_vowels("AEIOU") == 5


def test_binary_search():
    assert binary_search([1, 2, 3, 4, 5], 5) == 4
