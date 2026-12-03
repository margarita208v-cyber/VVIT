from calculations import analyze_numbers, calculate_average, count_positive, find_max

if __name__ == "__main__":
    assert calculate_average([10, 20, 30]) == 20
    assert find_max([-10, -5, -20]) == -5
    assert count_positive([-1, 0, 1]) == 1

    assert analyze_numbers([10, 20, 30]) == (10, 30, 20)

    print("Все проверки пройдены успешно!")
