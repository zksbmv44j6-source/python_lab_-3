import pytest

from calculations import analyze_numbers, calculate_average, count_positive, find_max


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


def test_analyze_positive_numbers():
    assert analyze_numbers([2, 4, 6]) == (2, 6, 4)


def test_analyze_negative_numbers():
    assert analyze_numbers([-6, -4, -2]) == (-6, -2, -4)


def test_analyze_mixed_numbers():
    assert analyze_numbers([-2, 0, 5]) == (-2, 5, 1)


def test_analyze_single_number():
    assert analyze_numbers([7]) == (7, 7, 7)


def test_analyze_empty_list():
    assert analyze_numbers([]) is None
