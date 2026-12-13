#!/usr/bin/env python3
import json, re, sys
cmd = json.load(sys.stdin)["tool_input"].get("command", "")
if re.search(r"drop\s+(table|database)|delete\s+from\s+[\w.]+\s*(;|\"|'|$)|rm\s+-rf|--force\b|terraform\s+destroy", cmd, re.I):
    print(f"BLOCKED by guardrail: {cmd}", file=sys.stderr)
    sys.exit(2)  # exit 2 = Claude Code cancels the command and shows the agent the reason
sys.exit(0)
