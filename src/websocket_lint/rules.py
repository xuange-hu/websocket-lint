"""Rules: WS001 no origin validation, WS002 no max size, WS003 no auth,
WS004 no heartbeat, WS005 no connection limit."""
from __future__ import annotations

from dataclasses import dataclass

from .model import WsConfig


@dataclass
class Issue:
    rule: str
    severity: str
    message: str
    fix: str
    where: str = ""


def check_config(cfg: WsConfig) -> list[Issue]:
    out: list[Issue] = []

    if not cfg.has_origin_validation:
        out.append(Issue(
            "WS001", "critical",
            "no origin validation (CSRF / cross-site WebSocket hijacking)",
            "validate the Origin header on every WebSocket handshake",
            cfg.path,
        ))

    if not cfg.has_max_message_size:
        out.append(Issue(
            "WS002", "high",
            "no max message size configured (memory exhaustion DoS)",
            "set a max message size limit on the WebSocket server",
            cfg.path,
        ))

    if not cfg.has_auth:
        out.append(Issue(
            "WS003", "high",
            "no authentication on WebSocket connections",
            "authenticate WebSocket connections before accepting them",
            cfg.path,
        ))

    if not cfg.has_heartbeat:
        out.append(Issue(
            "WS004", "medium",
            "no heartbeat/ping-pong configured (zombie connections)",
            "enable heartbeat/ping-pong to detect and close dead connections",
            cfg.path,
        ))

    if not cfg.has_connection_limit:
        out.append(Issue(
            "WS005", "medium",
            "no connection limit configured (resource exhaustion)",
            "set a connection limit to prevent resource exhaustion",
            cfg.path,
        ))

    return out


RULES = [
    ("WS001", "critical", "no origin validation (CSRF)"),
    ("WS002", "high", "no max message size configured (memory DoS)"),
    ("WS003", "high", "no authentication on WebSocket connections"),
    ("WS004", "medium", "no heartbeat/ping-pong configured"),
    ("WS005", "medium", "no connection limit configured"),
]
