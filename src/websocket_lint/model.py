"""WebSocket config model: normalize YAML/JSON WebSocket server configs."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


class ConfigError(ValueError):
    """Raised when a WebSocket config cannot be parsed."""


@dataclass
class WsConfig:
    path: str = ""
    has_origin_validation: bool = False
    has_max_message_size: bool = False
    has_auth: bool = False
    has_heartbeat: bool = False
    has_connection_limit: bool = False


def _extract(data: dict) -> WsConfig:
    cfg = WsConfig()
    cfg.has_origin_validation = bool(data.get("origin_validation") or data.get("check_origin") or data.get("verify_origin"))
    cfg.has_max_message_size = bool(data.get("max_message_size") or data.get("maxPayloadSize") or data.get("max_message_bytes"))
    cfg.has_auth = bool(data.get("auth") or data.get("authentication") or data.get("require_auth"))
    cfg.has_heartbeat = bool(data.get("heartbeat") or data.get("ping_interval") or data.get("ping_pong"))
    cfg.has_connection_limit = bool(data.get("connection_limit") or data.get("max_connections") or data.get("max_clients"))
    return cfg


def load(path: str | Path) -> WsConfig:
    p = Path(path)
    if not p.exists():
        raise ConfigError(f"no such file: {p}")
    try:
        text = p.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ConfigError(f"unreadable: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            import yaml  # type: ignore

            data = yaml.safe_load(text)
        except ImportError as exc:
            raise ConfigError("file is neither JSON nor YAML (PyYAML not installed)") from exc
        except Exception as exc:
            raise ConfigError(f"malformed YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError("config root must be a mapping")
    cfg = _extract(data)
    cfg.path = str(p)
    return cfg
