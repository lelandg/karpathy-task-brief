"""CLI entry point for karpathy-task-brief."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .brief import Brief
from .pack import pack_claude_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="karpathy-task-brief")
    subparsers = parser.add_subparsers(dest="command", required=True)

    brief_parser = subparsers.add_parser("brief", help="Generate a task brief.")
    brief_parser.add_argument("request", nargs="?")
    brief_parser.add_argument("-f", "--file", dest="request_file", type=Path)
    brief_parser.add_argument("-o", "--output", type=Path)

    pack_parser = subparsers.add_parser("pack-claude", help="Archive project-local Claude config.")
    pack_parser.add_argument("-d", "--directory", type=Path, default=Path.cwd())
    pack_parser.add_argument("-o", "--output", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "brief":
        request_text = _read_request(args.request, args.request_file, parser)
        markdown = Brief.from_request(request_text).to_markdown()
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(markdown)
        else:
            sys.stdout.write(markdown)
        return 0

    if args.command == "pack-claude":
        result = pack_claude_config(args.directory, args.output)
        sys.stdout.write(str(result.archive_path) + "\n")
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2


def _read_request(request: str | None, request_file: Path | None, parser: argparse.ArgumentParser) -> str:
    if request and request_file:
        parser.error("provide either a request string or --file, not both")
    if request_file:
        return request_file.read_text()
    if request:
        return request
    parser.error("a request string or --file is required")
    raise AssertionError("unreachable")


if __name__ == "__main__":
    raise SystemExit(main())
