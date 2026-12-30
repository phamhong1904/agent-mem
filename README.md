# agent-mem

Local-first memory server for MCP agents. One Python file, zero dependencies, one SQLite file.

Your agent forgets everything between sessions. `agent-mem` gives it a durable memory it can
search, version and roll back — without sending your context to a vendor.

- **MCP over stdio** (protocol `2024-11-05`), works with Claude Code, Cursor, Codex, Windsurf
- **Zero dependencies** — Python 3.8+ stdlib only (`sqlite3`, `json`, `re`)
- **SQLite + FTS5**, BM25 ranking, strict-AND → OR → substring fallback
- **Namespaces** per repo/agent, **versioned keys** with history + restore, soft delete + hard delete
- **No account, no network call, no telemetry** — data lives in `~/.agentmem/mem.db`

## Install

```sh
curl -fsSL https://agent-mem.pages.dev/install.sh | sh
```

Register with Claude Code:

```sh
claude mcp add agent-mem -- python3 ~/.agentmem/agentmem.py
```

Cursor / Windsurf / Codex — add to your MCP json:

```json
"agent-mem": { "command": "python3", "args": ["/home/YOU/.agentmem/agentmem.py"] }
```

Uninstall: `rm -rf ~/.agentmem` and delete that config line.

## Tools (9)

| tool | what it does |
|---|---|
| `memory_write` | store / update under `(ns, key)`, appends a version |
| `memory_search` | FTS5 search, BM25 ranked |
| `memory_list` | recent memories, optionally per namespace |
| `memory_get` | fetch one by id |
| `memory_history` | every version of a key |
| `memory_restore` | roll back a key to an older version |
| `memory_forget` | soft delete a key |
| `memory_delete` | hard delete by id |
| `memory_namespaces` | counts per namespace |

## CLI helpers

```sh
python3 agentmem.py --stats      # db path, row counts, namespaces
python3 agentmem.py --export out.json
```

## Env vars

| var | default |
|---|---|
| `AGENTMEM_DB` | `~/.agentmem/mem.db` |

## Self-test

```sh
python3 selftest.py    # drives the full JSON-RPC handshake: initialize, tools/list, tools/call
```

## License

MIT
