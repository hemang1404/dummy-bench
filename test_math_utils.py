from math_utils import factorial
import pytest

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1
    with pytest.raises(RecursionError): # This tests the failure
        factorial(-1)
    print("All tests passed.")

if __name__ == "__main__":
    test_factorial()
