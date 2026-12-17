def calculate_average(numbers):
    if not numbers:
        raise ValueError("Нельзя вычислить среднее пустого списка")
    return sum(numbers) / len(numbers)


def find_max(numbers):
    return max(numbers)


def count_positive(numbers):
    return sum(1 for number in numbers if number > 0)
