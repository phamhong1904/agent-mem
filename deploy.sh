#!/bin/bash
set -e
cd /root/agentmem/site
TOK=$(cat /root/.cf_token | tr -d ' \n\r')
export CLOUDFLARE_API_TOKEN="$TOK"
export CLOUDFLARE_ACCOUNT_ID=932655c262ad50bd3105563788d2c5ea
if [ "$1" = "create" ]; then
  npx --yes wrangler@3 pages project create agent-mem --production-branch=main 2>&1 | tail -15
else
  npx --yes wrangler@3 pages deploy . --project-name=agent-mem --branch=main --commit-dirty=true 2>&1 | tail -25
fi
