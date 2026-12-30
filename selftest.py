import json, os, subprocess, sys

env = dict(os.environ, AGENTMEM_DB="/tmp/agentmem_test/mem.db")
os.system("rm -rf /tmp/agentmem_test")

msgs = [
    {"jsonrpc": "2.0", "id": 1, "method": "initialize",
     "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "t", "version": "1"}}},
    {"jsonrpc": "2.0", "method": "notifications/initialized"},
    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
     "params": {"name": "memory_write", "arguments": {"content": "Deploy target is Hetzner Falkenstein, region eu-central", "key": "deploy.region", "ns": "projA", "tags": ["infra", "deploy"]}}},
    {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
     "params": {"name": "memory_write", "arguments": {"content": "Deploy target moved to Storj EU (was Hetzner Falkenstein)", "key": "deploy.region", "ns": "projA", "tags": ["infra"]}}},
    {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
     "params": {"name": "memory_write", "arguments": {"content": "User prefers terse answers, no tables", "ns": "projA", "tags": ["pref"]}}},
    {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "memory_search", "arguments": {"query": "where is deploy region", "ns": "projA"}}},
    {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "memory_history", "arguments": {"key": "deploy.region", "ns": "projA"}}},
    {"jsonrpc": "2.0", "id": 8, "method": "tools/call", "params": {"name": "memory_restore", "arguments": {"key": "deploy.region", "version": 1, "ns": "projA"}}},
    {"jsonrpc": "2.0", "id": 9, "method": "tools/call", "params": {"name": "memory_search", "arguments": {"query": "Falkenstein", "ns": "projA"}}},
    {"jsonrpc": "2.0", "id": 10, "method": "tools/call", "params": {"name": "memory_namespaces", "arguments": {}}},
    {"jsonrpc": "2.0", "id": 11, "method": "tools/call", "params": {"name": "memory_forget", "arguments": {"key": "deploy.region", "ns": "projA"}}},
    {"jsonrpc": "2.0", "id": 12, "method": "tools/call", "params": {"name": "memory_search", "arguments": {"query": "Falkenstein"}}},
    {"jsonrpc": "2.0", "id": 13, "method": "tools/call", "params": {"name": "memory_search", "arguments": {"query": "!!!"}}},
]

inp = "\n".join(json.dumps(m) for m in msgs) + "\n"
p = subprocess.run([sys.executable, "/root/agentmem/agentmem.py"], input=inp,
                   capture_output=True, text=True, env=env, timeout=60)
if p.returncode:
    print("STDERR:", p.stderr[:2000])
    sys.exit(1)
out = [json.loads(l) for l in p.stdout.splitlines() if l.strip()]
print("responses:", len(out))
for r in out:
    body = r.get("result", r.get("error"))
    if isinstance(body, dict) and "content" in body:
        txt = body["content"][0]["text"]
        print(f"[{r['id']}] isError={body['isError']}: {txt[:400]}")
    else:
        print(f"[{r['id']}] {json.dumps(body)[:300]}")
print("stderr:", p.stderr[:500])
