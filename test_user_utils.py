from user_utils import get_user_email

def test_get_user_email():
    db = {"1": {"email": "alice@example.com"}, "2": {"email": "bob@example.com"}}
    assert get_user_email(db, "1") == "alice@example.com"
    # This will throw KeyError
    try:
        get_user_email(db, "3")
    except KeyError:
        print("Caught expected KeyError")
        return
    assert False, "Should have raised KeyError"

if __name__ == "__main__":
    test_get_user_email()
