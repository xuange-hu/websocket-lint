# websocket-lint

Audit **WebSocket server configs** for the security issues that matter once
WebSocket is your real-time channel: missing origin validation (CSRF),
unbounded message size (memory exhaustion), missing auth (unauthenticated
connections), and missing heartbeat/ping-pong (zombie connections).

## Install

```bash
pip install websocket-lint
```

## Quick start (中文)

```bash
# 审计一个 WebSocket 服务配置
websocket-lint scan ws/server.yaml

# 列出规则
websocket-lint rules
```

退出码：0 干净 · 1 有发现 · 2 解析错误。

## Usage (English)

```bash
# audit one WebSocket server config
websocket-lint scan ws/server.yaml

# list the rule set
websocket-lint rules
```

Exit codes: 0 clean · 1 findings · 2 parse error.

## Rules

| ID | Severity | What it catches |
|----|----------|-----------------|
| WS001 | critical | No origin validation (CSRF / cross-site WebSocket hijacking) |
| WS002 | high | No max message size configured (memory exhaustion DoS) |
| WS003 | high | No authentication on WebSocket connections |
| WS004 | medium | No heartbeat/ping-pong configured (zombie connections) |
| WS005 | medium | No connection limit configured (resource exhaustion) |

## Test

```bash
python -m pytest -q
```

## Known limits

- Audits the *config text*, not the running server.
- Origin validation detection is config-key based; custom frameworks
  need a mapping file (planned).
