"""Command-line entry point for just_create."""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from dataclasses import replace

from . import __version__
from .config import Settings
from .core import greet
from .log import configure_logging, get_logger

logger = get_logger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser (kept separate for easy testing)."""
    parser = argparse.ArgumentParser(
        prog="just-create",
        description="A clean, modern Python project scaffold.",
    )
    parser.add_argument("name", nargs="?", help="name to greet (default: world)")
    parser.add_argument("-g", "--greeting", help="greeting word (overrides JUST_CREATE_GREETING)")
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="increase log verbosity (-v for info, -vv for debug)",
    )
    parser.add_argument("--debug", action="store_true", help="enable debug logging")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    args = build_parser().parse_args(argv)

    if args.debug or args.verbose > 1:
        configure_logging(logging.DEBUG)
    elif args.verbose:
        configure_logging(logging.INFO)

    settings = Settings.from_env()
    if args.greeting:
        settings = replace(settings, greeting=args.greeting)

    logger.debug("settings=%s, args=%s", settings, args)
    print(greet(args.name, settings=settings))
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
