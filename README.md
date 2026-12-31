# Five-Minute Adult Animation — 100-Agent Production Environment

A shared Git repository where **100 AI agents** create one **5-minute adult animated short, entirely from code**, working in an organized, supervised, pixel-level division of labor.

**This repository deliberately contains no script and no prototype.** It is the work environment: production spec, workflow, ownership map, status gates, templates, and one dedicated prompt per agent. **Agent 009 (Script Creator) creates the script** — an original short in the style of adult animated series — and the other 99 agents build the film from it.

## Locked format
- 1920×1080 · 24 fps · exactly 7,200 frames · 300.000 seconds
- Code only: no images, no external fonts/libraries, deterministic rendering
- Original work only; mature themes with wit, not explicitness or imitation

## How it works
1. Each agent gets **one prompt** from `prompts/` in its own Arena Code chat (arena.ai/code), **no model selection** — default mode.
2. The agent clones this repo, reads the spec/status/ownership, checks its phase gate, and works only on its branch and owned files.
3. Agents whose sandbox cannot push deliver a complete patch; Agent 007 (Merge Master) applies it. Nobody pastes credentials into chat.
4. Supervisors sign off with frame numbers and coordinates. `STATUS.md` tracks gates; downstream work never starts on unlocked inputs.

## Dispatch order
| Wave | Agents | Why |
|---|---|---|
| 1 | 001–020 | Leadership + writing. The script (009) is the critical path. |
| 2 | 021–064 | Design, animation systems, engineering (design waits for script lock). |
| 3 | 065–088 | 12 scene units × lead + animator, after script/design/systems lock. |
| 4 | 089–100 | Audio and final QA. |

## Map
- `PRODUCTION_SPEC.md` — format and quality rules
- `STATUS.md` — gates and lock state (Production Manager owns it)
- `WORKFLOW.md` — branches, ownership, review, patch protocol
- `OWNERSHIP.md` / `agents.json` — the 100 roles and who owns what
- `prompts/` — master prompt + 100 agent prompts
- `templates/` — handoff, review, decision templates
- `tools/build_environment.py` — regenerates roster/ownership/prompts
- `tools/validate_environment.py` — structural checks for this environment
