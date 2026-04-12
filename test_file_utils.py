from file_utils import count_lines
import os

def test_count_lines():
    with open("temp.txt", "w") as f:
        f.write("line1\nline2\nline3")
    assert count_lines("temp.txt") == 3
    os.remove("temp.txt")
    print("All tests passed.")

if __name__ == "__main__":
    test_count_lines()
