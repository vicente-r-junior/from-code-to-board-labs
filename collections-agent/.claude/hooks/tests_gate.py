#!/usr/bin/env python3
"""Stop hook: the agent can't say "done" while the tests fail (a sensor)."""
import json, subprocess, sys
event = json.load(sys.stdin)
if event.get("stop_hook_active"):      # already sent back once: don't loop forever
    sys.exit(0)
run = subprocess.run(["npm", "test", "--silent"], capture_output=True, text=True)
if run.returncode != 0:
    print("Tests are failing. You are not done:\n" + run.stdout[-800:], file=sys.stderr)
    sys.exit(2)                          # exit 2 = the agent does not stop; the reason goes back to it
sys.exit(0)
