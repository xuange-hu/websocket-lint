from websocket_lint.cli import main


def _write(tmp_path, name, obj):
    import json

    p = tmp_path / name
    p.write_text(json.dumps(obj), encoding="utf-8")
    return p


def test_scan_reports_and_exit_code(tmp_path, capsys):
    p = _write(tmp_path, "server.json", {})
    assert main(["scan", str(p)]) == 1
    out = capsys.readouterr().out
    assert "WS001" in out and "WS002" in out


def test_scan_clean_exit_zero(tmp_path, capsys):
    p = _write(tmp_path, "server.json", {
        "origin_validation": True, "max_message_size": 1048576,
        "auth": True, "heartbeat": True, "connection_limit": 1000,
    })
    assert main(["scan", str(p)]) == 0
    assert "no findings" in capsys.readouterr().out


def test_missing_file_exit_two(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "gone.json")]) == 2
    assert "no such file" in capsys.readouterr().err


def test_rules_subcommand(tmp_path, capsys):
    assert main(["rules"]) == 0
    out = capsys.readouterr().out
    assert "WS001" in out and "WS005" in out


def test_no_command_is_usage_error(capsys):
    import pytest

    with pytest.raises(SystemExit):
        main([])
