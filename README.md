# hello-claude

[![CI](https://github.com/vottie/hello-claude/actions/workflows/ci.yml/badge.svg)](https://github.com/vottie/hello-claude/actions/workflows/ci.yml)

A simple "Hello, World!" example in Python.

## Files

- `src/hello_claude/hello.py` — `HelloWorld` class with a `greet(name)` method.
- `src/hello_claude/main.py` — entry point; parses CLI arguments and calls `HelloWorld.greet`.
- `tests/test_hello.py` — runs the package as a subprocess and checks its output.

## Setup

```bash
pip install -e .
```

## Usage

```bash
python3 -m hello_claude.main
python3 -m hello_claude.main --name Claude
python3 -m hello_claude.main --name Claude --log-level DEBUG

# or, via the installed console script
hello-claude --name Claude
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
