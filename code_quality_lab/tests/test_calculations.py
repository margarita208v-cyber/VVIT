import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from calculations import analyze_numbers, calculate_average, count_positive, find_max


def test_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_max_mixed():
    assert find_max([3, 1, 4, 2]) == 4


def test_max_all_negative():
    assert find_max([-10, -5, -20]) == -5


def test_max_single():
    assert find_max([7]) == 7


def test_count_positive_mixed():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([1, 2, 3]) == 3


def test_count_positive_all_non_positive():
    assert count_positive([-1, 0, -2]) == 0


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_analyze_mixed():
    assert analyze_numbers([10, 20, 30]) == (10, 30, 20)


def test_analyze_all_negative():
    assert analyze_numbers([-10, -5, -20]) == (-20, -5, -35 / 3)


def test_analyze_single_value():
    assert analyze_numbers([5]) == (5, 5, 5)


def test_analyze_positive_only():
    assert analyze_numbers([1, 2, 3, 4]) == (1, 4, 2.5)


def test_analyze_with_zero():
    assert analyze_numbers([0, 0, 0]) == (0, 0, 0)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
        analyze_numbers([])
