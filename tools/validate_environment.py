#!/usr/bin/env python3
"""Structural checks for the production environment (not the film)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
agents = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))["agents"]
failures = []

def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)

check("100 agents, ids 1..100", len(agents) == 100 and [a["id"] for a in agents] == list(range(1, 101)))
owned = [p for a in agents for p in a["owns"]]
check("no ownership collisions", len(set(owned)) == len(owned))
check("one prompt per agent", all((ROOT / "prompts" / f"{a['id']:03d}-{a['slug']}.md").exists() for a in agents))
check("master prompt exists", (ROOT / "prompts" / "000-MASTER-PROMPT.md").exists())
check("agent 009 is Script Creator", agents[8]["slug"] == "script-creator")
# The environment must not smuggle in a script or prototype.
check("no script file yet", not (ROOT / "script" / "SCRIPT.md").exists())
check("no film prototype (no index.html / src/engine.js)",
      not (ROOT / "index.html").exists() and not (ROOT / "src" / "engine.js").exists())
for doc in ["README.md", "PRODUCTION_SPEC.md", "STATUS.md", "WORKFLOW.md", "OWNERSHIP.md"]:
    check(f"{doc} exists", (ROOT / doc).exists())

print("\nALL CHECKS PASSED" if not failures else f"\n{len(failures)} FAILURE(S)")
raise SystemExit(1 if failures else 0)
