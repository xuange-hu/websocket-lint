import json

import pytest

from websocket_lint.model import ConfigError, WsConfig, load


def _write(tmp_path, name, obj):
    p = tmp_path / name
    p.write_text(json.dumps(obj), encoding="utf-8")
    return p


def test_load_config(tmp_path):
    p = _write(tmp_path, "server.json", {
        "origin_validation": True,
        "max_message_size": 1048576,
        "auth": True,
        "heartbeat": True,
        "connection_limit": 1000,
    })
    cfg = load(p)
    assert isinstance(cfg, WsConfig)
    assert cfg.has_origin_validation is True
    assert cfg.has_max_message_size is True


def test_missing_file(tmp_path):
    with pytest.raises(ConfigError):
        load(tmp_path / "gone.json")


def test_malformed_root(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("[]", encoding="utf-8")
    with pytest.raises(ConfigError):
        load(p)
