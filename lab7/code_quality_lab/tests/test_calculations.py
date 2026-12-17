import pytest

from calculations import calculate_average, count_positive, find_max


def test_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_find_max_positive():
    assert find_max([3, 7, 1]) == 7


def test_find_max_negative():
    assert find_max([-10, -5, -20]) == -5


def test_count_positive_mixed():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_negative():
    assert count_positive([-3, -2, -1]) == 0

def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])