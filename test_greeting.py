from main import greet


def test_valid_name():
    assert greet("Asha") == "Namaskar, Asha — Python 3.14 & uv ready!"


def test_blank_name_fails():
    try:
        greet("   ")
        assert False, "Expected ValueError for blank name"
    except ValueError:
        pass


if __name__ == "__main__":
    test_valid_name()
    test_blank_name_fails()
    print("All greeting spec tests passed!")