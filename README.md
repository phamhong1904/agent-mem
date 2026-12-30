# agent-mem

[![MCP](https://img.shields.io/badge/MCP-2024--11--05-blue)](https://modelcontextprotocol.io)
[![Python](https://img.shields.io/badge/python-3.8%2B%20stdlib-3776AB?logo=python&logoColor=white)](#install)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Deps](https://img.shields.io/badge/dependencies-0-brightgreen)](#install)

Repo: `github.com/phamhong1904/agent-mem` · Site: `agent-mem.pages.dev`

One Python file, zero dependencies, one SQLite file. Your agent forgets everything between sessions — `agent-mem` gives it a durable memory it can search, version and roll back, without sending your context to a vendor.

- **MCP over stdio** (protocol `2024-11-05`), works with Claude Code, Cursor, Codex, Windsurf
- **Zero dependencies** — Python 3.8+ stdlib only (`sqlite3`, `json`, `re`)
- **SQLite + FTS5**, BM25 ranking, strict-AND → OR → substring fallback
- **Namespaces** per repo/agent, **versioned keys** with history + restore, soft delete + hard delete
- **No account, no network call, no telemetry** — data lives in `~/.agentmem/mem.db`

## Install

```sh
curl -fsSL https://agent-mem.pages.dev/install.sh | sh
```

Or straight from this repo:

```sh
git clone https://github.com/phamhong1904/agent-mem && cd agent-mem
python3 agentmem.py --selftest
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

## Try it online

Browse the tools and quality score on the [Glama listing](https://glama.ai/mcp/servers/phamhong1904/agent-mem) — or test the server in the browser with [MCP Inspector](https://glama.ai/mcp/inspector) without installing anything.

[![agent-mem MCP server](https://glama.ai/mcp/servers/phamhong1904/agent-mem/badges/score.svg)](https://glama.ai/mcp/servers/phamhong1904/agent-mem)

## Why not a markdown file or a hosted memory API?

- **Markdown file**: no ranking, no versions, no namespaces — your agent reads 200 lines to find one fact. FTS5 + BM25 returns the right snippet in one call.
- **Hosted memory API**: your codebase context leaves your machine, needs an account, and dies when the vendor changes pricing. `agent-mem` is a single `.db` file you can copy, diff and back up.
- **Versioned keys**: `(namespace, key)` writes append a version, so an agent that learns something wrong can be rolled back with `memory_restore`.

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
