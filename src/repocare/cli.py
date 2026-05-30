from __future__ import annotations

import argparse
import os
import sys

from .github import GitHubError, fetch_report
from .render import render_json, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repo-care",
        description="Audit open-source repository maintenance signals.",
    )
    parser.add_argument("repository", help="GitHub repo as owner/repo or URL")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format",
    )
    parser.add_argument(
        "--token",
        default=os.environ.get("GITHUB_TOKEN"),
        help="GitHub token; defaults to GITHUB_TOKEN",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        report = fetch_report(args.repository, args.token)
    except (GitHubError, ValueError) as exc:
        print(f"repo-care: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(render_json(report))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

