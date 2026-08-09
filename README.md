# hello-claude

[![CI](https://github.com/vottie/hello-claude/actions/workflows/ci.yml/badge.svg)](https://github.com/vottie/hello-claude/actions/workflows/ci.yml)

A minimal REST API that echoes a greeting. No UI.

## Files

- `hello.py` — `HelloWorld` class with a `greet(name)` method, returns the greeting string.
- `app.py` — FastAPI app: `GET /hello` and `GET /health`.
- `main.py` — entry point; parses CLI arguments and starts the API server via uvicorn.
- `tests/test_hello.py` — unit test: calls `HelloWorld.greet()` directly.
- `tests/test_api.py` — system test: exercises `/hello` and `/health` through FastAPI's `TestClient`.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python3 main.py
python3 main.py --host 0.0.0.0 --port 8000
python3 main.py --log-level debug
```

```bash
curl "http://127.0.0.1:8000/hello?name=Claude"
# {"message":"Hello, Claude!"}

curl "http://127.0.0.1:8000/health"
# {"status":"ok"}
```

### Options

| Option | Default | Description |
| --- | --- | --- |
| `--host` | `127.0.0.1` | Host to bind |
| `--port` | `8000` | Port to bind |
| `--log-level` | `info` | Logging level (`debug`, `info`, `warning`, `error`, `critical`) |

## Test

```bash
pip install -r requirements-dev.txt
python3 tests/test_hello.py
python3 tests/test_api.py
```

## Development setup

```bash
pip install pre-commit
pre-commit install
```

This runs `ruff check`/`ruff format` on commit and the test suite on push.
