import os
import sqlite3
import subprocess

import pytest

import exercise1
from exercise1 import *


# bug report 1
def test_r1_is_even_handles_negative_and_zero_correctly():
    assert is_even(-4) is True
    assert is_even(0) is True


# bug report 2
def test_r2_double_twice_the_number():
    assert double(5) == 10


# bug report 3
def test_r3_rectangle_area():
    assert rectangle_area(5, 3) == 15
