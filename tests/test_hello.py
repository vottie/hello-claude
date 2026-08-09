import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from hello import HelloWorld


def test_greet_default():
    assert HelloWorld().greet() == "Hello, World!"


def test_greet_with_name():
    assert HelloWorld().greet("Claude") == "Hello, Claude!"


if __name__ == "__main__":
    test_greet_default()
    test_greet_with_name()
    print("test_hello: PASSED")
