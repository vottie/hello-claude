import subprocess
import sys


def test_hello_output():
    result = subprocess.run(
        [sys.executable, "-m", "hello_claude.main"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "Hello, World!\n"


if __name__ == "__main__":
    test_hello_output()
    print("test_hello_output: PASSED")
