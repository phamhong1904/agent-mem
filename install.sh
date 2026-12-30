#!/bin/sh
# agent-mem installer — installs a single Python file, no dependencies.
set -eu

BASE="${AGENTMEM_BASE:-https://agent-mem.pages.dev}"
DIR="$HOME/.agentmem"
TARGET="$DIR/agentmem.py"

PY=""
for c in python3 python; do
  if command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "python3 not found. Install Python 3.8+ first." >&2
  exit 1
fi

"$PY" - <<'EOF'
import sys
sys.exit(0 if sys.version_info >= (3, 8) else 1)
EOF
if [ $? -ne 0 ]; then
  echo "Python 3.8+ required (found $($PY -V 2>&1))." >&2
  exit 1
fi

mkdir -p "$DIR"
echo "-> downloading $BASE/agentmem.py"
if command -v curl >/dev/null 2>&1; then
  curl -fsSL "$BASE/agentmem.py" -o "$TARGET.tmp"
else
  wget -qO "$TARGET.tmp" "$BASE/agentmem.py"
fi
mv "$TARGET.tmp" "$TARGET"
chmod +x "$TARGET"

"$PY" "$TARGET" --version

echo
echo "Installed: $TARGET"
echo "Data will live in: $DIR/mem.db"
echo
echo "Register with your MCP client:"
echo "  Claude Code:  claude mcp add agent-mem -- $PY $TARGET"
echo "  Cursor/Codex: add to mcpServers -> {\"agent-mem\": {\"command\": \"$PY\", \"args\": [\"$TARGET\"]}}"
echo
echo "Inspect: $PY $TARGET --stats"
echo "Uninstall: rm -rf $DIR   (then remove the entry from your MCP config)"
