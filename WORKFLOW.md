# Workflow — 100 agents, one repository, no chaos

## Principles
1. **One film, one repo, one `main`.** Main is always clean and valid.
2. **Ownership is law.** Edit only your owned paths (`agents.json`). Need a change elsewhere? Request it in your handoff note.
3. **Gates before work.** Check `STATUS.md`; never build on an unlocked script/design.
4. **Supervisors sign with evidence** — frame numbers, coordinates, test output.
5. **No credentials in chat or code, ever.**

## Branches & commits
- Branch: `agent/NNN-slug`. Commits: `agent-NNN: <change> (frames AAAA-BBBB)` when relevant.
- One concern per pull request; small, reviewable commits.

## Arena protocol (arena.ai/code, no model selection)
Each agent is dispatched as its own new Code chat in default mode. In battle mode two anonymous models may answer the same prompt: both are the same agent role; the Merge Master / supervisor picks the better patch or merges the best of both, and records the choice in the merge log.
1. Agent clones this repo, reads README → PRODUCTION_SPEC → STATUS → WORKFLOW → OWNERSHIP → its prompt.
2. Agent works on its branch in its sandbox and reports in the fixed format from its prompt.
3. If it cannot push (expected for many sandboxes), it delivers a complete patch; Agent 007 applies it, verifies ownership + validation, opens the PR.
4. Supervisors review; Merge Master merges in dependency order. Nobody claims a push that did not happen.

## Waves
1. **001–020** leadership + writing (script is critical path).
2. **021–064** design (after script lock), animation systems, engineering.
3. **065–088** scene units, after script/design/systems lock and frame ranges assigned.
4. **089–100** audio, QA, final QC.

## Review checklist
- [ ] Only owned paths changed
- [ ] Validation passes (or honestly reported as not existing yet)
- [ ] Deterministic; frame ranges stated; continuity checked
- [ ] Handoff note updated
- [ ] Supervisor sign-off with evidence

## Conflicts
Owner vs owner → supervisor decides. Supervisor vs supervisor → Showrunner decides and logs it in `docs/decisions.md`.
