"""websocket-lint — WebSocket config auditor."""
__version__ = "0.1.0"

from websocket_lint.model import ConfigError, WsConfig, load
from websocket_lint.rules import RULES, check_config
from websocket_lint.engine import Report, exit_code, scan_file, scan_paths, summary_line

__all__ = [
    "ConfigError", "WsConfig", "load",
    "RULES", "check_config",
    "Report", "exit_code", "scan_file", "scan_paths", "summary_line",
]
