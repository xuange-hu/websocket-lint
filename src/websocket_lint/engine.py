"""Engine: run the rule set over one or more WebSocket configs."""
from __future__ import annotations

from dataclasses import dataclass, field

from .model import ConfigError, WsConfig, load
from .rules import check_config


@dataclass
class Report:
    source: str
    issues: list = field(default_factory=list)
    errors: list = field(default_factory=list)


def scan_file(path: str):
    try:
        cfg = load(path)
    except ConfigError as exc:
        return Report(source=str(path), errors=[str(exc)])
    return Report(source=str(path), issues=check_config(cfg))


def scan_paths(paths: list[str]) -> list[Report]:
    return [scan_file(p) for p in paths]


def summary_line(report: Report) -> str:
    if report.errors:
        return f"{report.source}: {report.errors[0]}"
    sev = {}
    for i in report.issues:
        sev[i.severity] = sev.get(i.severity, 0) + 1
    parts = [f"{v} {k}" for k, v in sorted(sev.items(), reverse=True)]
    body = ", ".join(parts) if parts else "no findings"
    return f"{report.source}: {len(report.issues)} findings ({body})"


SEV_RANK = {"critical": 4, "high": 3, "medium": 2, "low": 1, "info": 0}


def exit_code(report: Report, fail_on: str = "high") -> int:
    if report.errors:
        return 2
    worst = max((SEV_RANK.get(i.severity, 0) for i in report.issues), default=0)
    threshold = {"critical": 4, "high": 3, "medium": 2, "low": 1, "info": 0, "none": -1, "error": 3}[fail_on]
    return 1 if worst >= threshold else 0
