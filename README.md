# hello-claude

[![CI](https://github.com/vottie/hello-claude/actions/workflows/ci.yml/badge.svg)](https://github.com/vottie/hello-claude/actions/workflows/ci.yml)

A simple "Hello, World!" example in Python.

## Files

- `hello.py` — `HelloWorld` class with a `greet(name)` method.
- `main.py` — entry point; parses CLI arguments and calls `HelloWorld.greet`.
- `tests/test_hello.py` — runs `main.py` as a subprocess and checks its output.

## Usage

```bash
python3 main.py
python3 main.py --name Claude
python3 main.py --name Claude --log-level DEBUG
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

## Development setup

```bash
pip install pre-commit
pre-commit install
```

This runs `ruff check`/`ruff format` on commit and the test suite on push.
