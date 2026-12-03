def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список не может быть пустым")
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


def find_max(numbers):
    if not numbers:
        raise ValueError("Список не может быть пустым")
    maximum = numbers[0]
    for number in numbers[1:]:
        if number > maximum:
            maximum = number
    return maximum


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


def analyze_numbers(numbers):
    if not numbers:
        raise ValueError("Список не может быть пустым")

    total = 0
    minimum = numbers[0]
    maximum = numbers[0]

    for number in numbers:
        total += number
        if number > maximum:
            maximum = number
        if number < minimum:
            minimum = number

    average = total / len(numbers)
    return minimum, maximum, average
