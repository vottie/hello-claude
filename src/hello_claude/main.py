import argparse
import logging

from hello_claude.hello import HelloWorld


def parse_args():
    parser = argparse.ArgumentParser(description="Print a hello world greeting.")
    parser.add_argument("--name", default="World", help="Name to greet")
    parser.add_argument(
        "--log-level",
        default="WARNING",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Logging level",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=args.log_level)
    logger = logging.getLogger(__name__)

    logger.info("Starting greeting for name=%s", args.name)
    HelloWorld().greet(args.name)
    logger.info("Finished greeting")


if __name__ == "__main__":
    main()
