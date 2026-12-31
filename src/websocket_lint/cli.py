"""CLI: websocket-lint scan | rules."""
from __future__ import annotations

import argparse
import sys

from . import __version__
from .engine import Report, exit_code, scan_file, scan_paths, summary_line
from .rules import RULES


def _emit(reports: list[Report], args) -> int:
    code = 0
    for r in reports:
        if r.errors:
            print(f"websocket-lint: {r.source}: {r.errors[0]}", file=sys.stderr)
            code = max(code, 2)
            continue
        for i in r.issues:
            print(f"{i.rule}  {i.severity}  {i.message}")
            print(f"        fix: {i.fix}")
        print(summary_line(r))
        code = max(code, exit_code(r, args.fail_on))
    return code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="websocket-lint",
        description="Audit WebSocket server configs for missing origin validation, unbounded message size, missing auth and missing heartbeat.",
    )
    parser.add_argument("--version", action="version", version=f"websocket-lint {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="audit WebSocket config file(s)")
    p_scan.add_argument("paths", nargs="+", help="config files (YAML/JSON)")
    p_scan.add_argument("--fail-on", default="high",
                        choices=["critical", "high", "medium", "low", "info", "none", "error"])
    p_scan.add_argument("-o", "--output", help="write the report to this file")

    sub.add_parser("rules", help="list the rule set")

    args = parser.parse_args(argv)

    if args.command == "rules":
        for rid, sev, desc in RULES:
            print(f"{rid}  {sev}  {desc}")
        return 0

    reports = scan_paths(args.paths)
    if args.output:
        import contextlib

        with open(args.output, "w", encoding="utf-8") as fh:
            with contextlib.redirect_stdout(fh):
                code = _emit(reports, args)
    else:
        code = _emit(reports, args)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
