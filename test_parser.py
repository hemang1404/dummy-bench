from parser import extract_hashtags

def test_extract_hashtags():
    assert extract_hashtags("hello #world") == ["#world"]
    assert extract_hashtags("no tags here") == []
    assert extract_hashtags(None) == [] # Will throw AttributeError
    print("All tests passed.")

if __name__ == "__main__":
    test_extract_hashtags()
