from websocket_lint.model import WsConfig
from websocket_lint.rules import RULES, check_config


def _cfg(**kw):
    base = dict(path="t.yaml")
    base.update(kw)
    return WsConfig(**base)


def test_clean_config_is_silent():
    cfg = _cfg(has_origin_validation=True, has_max_message_size=True,
               has_auth=True, has_heartbeat=True, has_connection_limit=True)
    assert check_config(cfg) == []


def test_ws001_no_origin():
    assert any(i.rule == "WS001" for i in check_config(_cfg()))


def test_ws002_no_max_size():
    assert any(i.rule == "WS002" for i in check_config(_cfg(has_max_message_size=False)))


def test_ws003_no_auth():
    assert any(i.rule == "WS003" for i in check_config(_cfg(has_auth=False)))


def test_ws004_no_heartbeat():
    assert any(i.rule == "WS004" for i in check_config(_cfg(has_heartbeat=False)))


def test_ws005_no_limit():
    assert any(i.rule == "WS005" for i in check_config(_cfg(has_connection_limit=False)))


def test_rules_table_complete():
    ids = {r[0] for r in RULES}
    assert {"WS001", "WS002", "WS003", "WS004", "WS005"} == ids
