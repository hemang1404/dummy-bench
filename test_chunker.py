from chunker import chunk_list

def test_chunk_list():
    assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk_list([], 2) == []
    print("All tests passed.")

if __name__ == "__main__":
    test_chunk_list()
