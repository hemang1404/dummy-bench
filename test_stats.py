from stats import calculate_average

def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20
    assert calculate_average([0, 0]) == 0
    assert calculate_average([]) == 0 # This will throw ZeroDivisionError
    print("All tests passed.")

if __name__ == "__main__":
    test_calculate_average()
