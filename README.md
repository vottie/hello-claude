# hello-claude

[![CI](https://github.com/vottie/hello-claude/actions/workflows/ci.yml/badge.svg)](https://github.com/vottie/hello-claude/actions/workflows/ci.yml)

A simple "Hello, World!" example in Python.

## Files

- `src/hello.py` — `HelloWorld` class with a `greet(name)` method.
- `src/main.py` — entry point; parses CLI arguments and calls `HelloWorld.greet`.
- `tests/test_hello.py` — runs `src/main.py` as a subprocess and checks its output.

## Usage

```bash
python3 src/main.py
python3 src/main.py --name Claude
python3 src/main.py --name Claude --log-level DEBUG
```

### Options

| Option | Default | Description |
| --- | --- | --- |
| `--name` | `World` | Name to greet |
| `--log-level` | `WARNING` | Logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`) |

## Test

```bash
python3 tests/test_hello.py
```
