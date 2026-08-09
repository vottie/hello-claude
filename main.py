import argparse
import logging

import uvicorn


def parse_args():
    parser = argparse.ArgumentParser(description="Run the hello-claude API server.")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind")
    parser.add_argument(
        "--log-level",
        default="info",
        choices=["debug", "info", "warning", "error", "critical"],
        help="Logging level",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=args.log_level.upper())

    uvicorn.run("app:app", host=args.host, port=args.port, log_level=args.log_level)


if __name__ == "__main__":
    main()
