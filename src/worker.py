"""Executed with isolated Python, in a new Seatbelt process for each turn."""
import json
import sys

request = json.load(sys.stdin)
messages = request["messages"]
if request["adapter"] == "mock":
    print(json.dumps({"candidate": "by assumption"}))
elif request["adapter"] == "baseline":
    print(json.dumps({"candidate": "by solve_by_elim"}))
elif request["adapter"] in ("api", "opencode", "ollama"):
    print(json.dumps({"messages": messages}))
else:
    raise ValueError("unknown adapter")
