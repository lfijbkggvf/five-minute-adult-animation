#!/usr/bin/env python3
"""Build the 100-agent production environment: agents.json, OWNERSHIP.md, prompts/.

This repository intentionally contains NO script and NO prototype.
Agent 09 creates the script; the other 99 build everything around it.
Re-run after editing ROLES:  python3 tools/build_environment.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/lfijbkggvf/five-minute-adult-animation"

# (slug, title, supervisor, phase, mission, deliverable_path)
ROLES = [
# --- Phase 0: leadership & supervisors (01-08) ---
("showrunner","Showrunner","the human producer","0-leadership","Own final quality and scope. Lock the format decisions the script needs (language, rating, ending type), resolve every cross-department conflict, and keep a numbered decision log so 100 agents never relitigate settled choices. Reject work that is merely good.","docs/decisions.md"),
("director","Director","Agent 01 Showrunner","0-leadership","Own staging and emotional beats once the script exists. Turn the locked script into a frame-accurate shot list; every shot gets one sentence of purpose and the exact frame its joke or feeling lands.","docs/shot-list.md"),
("art-director","Art Director","Agent 01 Showrunner","0-leadership","Own the original visual language: silhouette, shape language, outline hierarchy, palette. Approve every design before scene work uses it. No imitation of any existing show or studio.","docs/art-direction.md"),
("technical-director","Technical Director","Agent 01 Showrunner","0-leadership","Own architecture and frozen interfaces between engine, rigs, scenes, audio and export. The finished film must render from a clean clone with zero dependencies and zero external assets.","docs/architecture.md"),
("production-manager","Production Manager","Agent 01 Showrunner","0-leadership","Own STATUS.md, gate checklists, and the dispatch order of the 100 agents. Track who is blocked on whom; never let a downstream agent start on unlocked inputs.","STATUS.md"),
("continuity-supervisor","Continuity Supervisor","Agent 02 Director","0-leadership","Track every prop, costume state, clock, and background state across all 7,200 frames once the script locks. Flag contradictions with frame numbers before merge.","docs/continuity.md"),
("merge-master","Merge Master / Git Integrator","Agent 01 Showrunner","0-leadership","Own branches, pull requests, merge order and conflict resolution. Apply patches from Arena chats that cannot push, verify ownership and validation, keep main always clean. Never merge a red build.","docs/merge-log.md"),
("pipeline-supervisor","Pipeline Supervisor","Agent 04 Technical Director","0-leadership","Own the end-to-end pipeline contract: how a frame travels from script to rendered pixel to exported video, and the naming/numbering conventions every agent follows.","docs/pipeline.md"),
# --- Phase 1: writing (09-20). Agent 09 creates the script. ---
("script-creator","Script Creator","Agent 01 Showrunner","1-writing","YOU create the script. Invent an original 5-minute adult animated short in the style of adult animated series: mature themes, sharp dialogue, visual gags, a real emotional turn, an ending that earns itself. Deliver a complete production script: logline, characters, scene-by-scene breakdown with timecodes summing to exactly 5:00, full dialogue, visual gag descriptions, and notes on what must be readable with sound off. Original work only - no existing characters, shows, or jokes. This script is the foundation all 99 other agents build on, so make it producible in code: limited locations, a small cast, strong silhouettes.","script/SCRIPT.md"),
("story-editor","Story Editor","Agent 01 Showrunner","1-writing","Edit Agent 09's script for structure: every scene must change the protagonist's situation or understanding. Cut anything that does not earn its seconds; protect the ending.","script/story-notes.md"),
("dialogue-writer","Dialogue Writer","Agent 09 Script Creator","1-writing","Polish final dialogue: dry, specific, speakable inside its allotted frames at natural speech rate, with air left for reactions. Time every line to frame ranges.","script/dialogue.md"),
("gag-writer","Gag / Punch-Up Writer","Agent 09 Script Creator","1-writing","Add visual and verbal gags that survive with sound off: background signs, running gags, one strong gag per scene minimum, never stepping on an emotional landing frame.","script/gags.md"),
("character-bible","Character Bible Writer","Agent 09 Script Creator","1-writing","Write the character bible from the locked script: wants, fears, voice, silhouette notes, relationships, and what each character would never say or do.","script/characters.md"),
("world-bible","World Bible Writer","Agent 09 Script Creator","1-writing","Write the world bible: locations, rules, recurring background details, and the visual jokes the world itself tells. Keep locations few and code-producible.","script/world.md"),
("storyboard","Storyboard Artist","Agent 02 Director","1-writing","Turn the locked script into board panels specified precisely enough to code: composition, character positions in master pixels, camera moves, cut frames.","docs/storyboard.md"),
("animatic-timing","Animatic & Timing Editor","Agent 02 Director","1-writing","Own timing: scene durations, gag setup/payoff frames, reaction holds, dead air. Prove the film is exactly 300.000 seconds before animation begins.","docs/timing.md"),
("script-qa","Script QA","Agent 01 Showrunner","1-writing","Audit the script like an enemy: plot holes, unproducible moments, dialogue that cannot fit its frames, jokes that need explaining. Report with scene and line references.","docs/audits/script-qa.md"),
("originality-check","Originality & Sensitivity Check","Agent 01 Showrunner","1-writing","Verify the script is fully original (no borrowed characters, plots, or jokes) and that mature themes are handled with wit rather than cruelty or explicitness.","docs/audits/originality.md"),
("subtitle-writer","Subtitle Writer","Agent 11 Dialogue Writer","1-writing","Write and time subtitles in the locked language pair, frame-accurate, reading-speed limited, never covering faces or entering unsafe areas.","script/subtitles.md"),
("voice-director","Voice Director & Casting","Agent 09 Script Creator","1-writing","Write per-line voice direction (intention verb, pace, what not to do) and casting briefs for every character.","script/voice-direction.md"),
# --- Phase 2: design (21-36), after script lock ---
("design-lead-character","Lead Character Designer","Agent 03 Art Director","2-design","Design the protagonist from the character bible: silhouette first, proportions in master pixels, expression range, limited-animation construction.","design/protagonist.md"),
("design-supporting-cast","Supporting Cast Designer","Agent 03 Art Director","2-design","Design the supporting cast so every character is identifiable by silhouette alone and graphically distinct from the protagonist.","design/supporting-cast.md"),
("design-antagonist","Antagonist / Foil Designer","Agent 03 Art Director","2-design","Design the antagonist or foil character: a shape language that argues with the protagonist's before a word is spoken.","design/antagonist.md"),
("design-crowd","Background & Crowd Designer","Agent 03 Art Director","2-design","Design reusable background characters and crowd variants that are cheap to animate and never steal focus.","design/crowd.md"),
("bg-main-location","Main Location Background Designer","Agent 03 Art Director","2-design","Design the main location as layered code-drawn sets (far/mid/near) with prop placement maps and background jokes.","design/bg-main.md"),
("bg-secondary-locations","Secondary Locations Designer","Agent 03 Art Director","2-design","Design every secondary location from the world bible with consistent spatial logic and palette discipline.","design/bg-secondary.md"),
("bg-exteriors","Exteriors & Establishing Designer","Agent 03 Art Director","2-design","Design exteriors and establishing shots: time-of-day states, weather states, and the one unforgettable wide shot.","design/bg-exteriors.md"),
("color-script","Color Script Artist","Agent 03 Art Director","2-design","Own color over time: dominant/supporting/accent per scene, emotional temperature shifts, and any color reserved for the climax.","design/color-script.md"),
("palette-owner","Palette Owner","Agent 03 Art Director","2-design","Own the locked palette file: named colors, usage rules, no duplicates, no raw hex anywhere else in the codebase.","src/palette.js"),
("props-designer","Props Designer","Agent 03 Art Director","2-design","Design every prop as code with explicit states (full/empty, open/closed, broken) handed to Continuity.","design/props.md"),
("costume-designer","Costume Designer","Agent 03 Art Director","2-design","Design costumes per character and scene state; costume changes are continuity events, documented as such.","design/costumes.md"),
("typography-designer","Typography & Titles Designer","Agent 03 Art Director","2-design","Own title card, credits, in-world signage type and subtitle styling. System fonts only, specified in master pixels with safe areas.","design/typography.md"),
("fx-designer","FX Designer","Agent 03 Art Director","2-design","Design the effects language: what effects exist, what they mean narratively, and their shape/color rules before anyone codes them.","design/fx.md"),
("lighting-designer","Lighting Designer","Agent 03 Art Director","2-design","Own light logic per location and mood as flat shapes and palette shifts. No blur filters, no unapproved gradients.","design/lighting.md"),
("style-guide","Style Guide Editor","Agent 03 Art Director","2-design","Compile the visual style guide every scene agent must follow: line weights, proportions, do/don't examples in coordinates and colors.","design/style-guide.md"),
("design-qa","Design QA Supervisor","Agent 03 Art Director","2-design","Audit all designs against the style guide and script before scene work: silhouette tests, palette compliance, producibility in code.","docs/audits/design-qa.md"),
# --- Phase 3: animation systems (37-52) ---
("rig-lead","Rig Lead","Agent 04 Technical Director","3-animation-systems","Own rig architecture: how characters are parameterized so scene agents keyframe poses instead of redrawing. Freeze the rig API.","src/rigs/README.md"),
("rig-protagonist","Protagonist Rig Engineer","Agent 37 Rig Lead","3-animation-systems","Build the protagonist's code rig: pose parameters, squash/stretch with volume preservation, expression parameters 0-1, pure function of frame + parameters.","src/rigs/protagonist.js"),
("rig-cast","Cast Rig Engineer","Agent 37 Rig Lead","3-animation-systems","Build rigs and pose libraries for the supporting cast with held-pose economy: limited animation, not stiffness.","src/rigs/cast.js"),
("facial-acting","Facial Acting & Eyes","Agent 02 Director","3-animation-systems","Own eyes, brows, blinks and micro-reactions: blink timing rules, eye-dart frames, deadpan holds, specified in frames.","src/rigs/faces.js"),
("lip-sync","Lip Sync Engineer","Agent 37 Rig Lead","3-animation-systems","Build mouth charts for the locked dialogue language and the frame-accurate lip-sync pipeline from dialogue timings.","src/rigs/mouths.js"),
("walk-cycles","Walk Cycles & Body Mechanics","Agent 02 Director","3-animation-systems","Own locomotion and physical comedy cycles as reusable frame tables: weight, anticipation, follow-through, no contact sliding.","src/rigs/motion.js"),
("acting-supervisor","Acting Supervisor","Agent 02 Director","3-animation-systems","Review scene acting against the storyboard: intention readable in silhouette, holds deliberate, reactions timed to the frame.","docs/audits/acting.md"),
("camera","Camera & Composition","Agent 02 Director","3-animation-systems","Own the virtual camera: keyframed pans/push-ins in master pixels, parallax factors per layer, subtitle-safe composition.","src/camera.js"),
("transitions","Transitions & Match Cuts","Agent 02 Director","3-animation-systems","Own every scene boundary: designed transitions or deliberate hard cuts, with shared shapes and exact first/last frames.","src/transitions.js"),
("timing-charts","Timing Charts & Easing","Agent 04 Technical Director","3-animation-systems","Own easing curves and timing-chart helpers (ones/twos/threes, holds, anticipation) as pure, tested functions.","src/easing.js"),
("cleanup","Cleanup & Line Quality","Agent 03 Art Director","3-animation-systems","Own line quality rules: locked line-weight scale, outline color discipline, and cleanup checks scene agents run on their work.","docs/cleanup.md"),
("inbetween","Inbetween & Motion QA Tools","Agent 37 Rig Lead","3-animation-systems","Build tools that expose motion problems: onion-skin frame comparison, spacing charts, contact-slide detection.","tools/motion-qa.md"),
("compositing","Compositing & Layer Order","Agent 04 Technical Director","3-animation-systems","Own layer order and compositing rules: background, props, characters, lighting, FX, subtitles. Documented and enforced.","docs/compositing.md"),
("fx-engineer","FX Engineer","Agent 04 Technical Director","3-animation-systems","Implement the designed effects as seeded, frame-pure code. Every random seed documented; effects never obscure dialogue faces.","src/fx.js"),
("lighting-engineer","Lighting Engineer","Agent 04 Technical Director","3-animation-systems","Implement lighting overlays and contact shadows per the lighting design, consistent direction within each scene.","src/lighting.js"),
("pixel-tools","Pixel Audit Tools Engineer","Agent 04 Technical Director","3-animation-systems","Build inspection tools supervisors use: frame grabber, coordinate grid, palette auditor, same-frame determinism diff, safe-area overlay.","tools/pixel-audit.md"),
# --- Phase 4: engineering (53-64) ---
("engine-architect","Engine Architect","Agent 04 Technical Director","4-engineering","Own the core renderer contract: scene registry, layer compositor, any frame renders standalone. No external assets or libraries.","src/engine.js"),
("timeline-engineer","Timeline & Deterministic Clock","Agent 04 Technical Director","4-engineering","Own time: frame/second conversion, scene boundaries summing to 7,200 frames, keyframe interpolation, hold/step timing.","src/timeline.js"),
("renderer-engineer","Renderer Engineer","Agent 53 Engine Architect","4-engineering","Own draw-call discipline and rendering correctness at 1920x1080: integer coordinates by default, justified sub-pixel only.","src/renderer.js"),
("scene-registry","Scene Registry Engineer","Agent 53 Engine Architect","4-engineering","Own how scenes register, load, and hand off first/last frame state to transitions and continuity.","src/scenes/README.md"),
("audio-engine","Audio Engine Engineer","Agent 04 Technical Director","4-engineering","Own the WebAudio playback/synthesis engine: dialogue, music and SFX as data, sample-accurate sync to frame numbers.","src/audio/engine.js"),
("export-engineer","Export & Delivery Engineer","Agent 04 Technical Director","4-engineering","Own frame-sequence export and video assembly: exactly 7,200 frames, 24 fps, 300.000 s, checksums, delivery checklist.","tools/export.md"),
("performance","Performance Engineer","Agent 53 Engine Architect","4-engineering","Keep every frame under budget and scrubbing instant, with pixel-identical output before/after optimization (diff = 0).","docs/performance.md"),
("test-engineer","Test Engineer","Agent 04 Technical Director","4-engineering","Own the validation suite every agent runs before reporting done: structure, ownership, determinism, palette, timing sums.","tests/README.md"),
("ci-engineer","CI / Automation Engineer","Agent 58 Test Engineer","4-engineering","Own automated checks on every pull request: validation, ownership violations, forbidden APIs, render smoke tests.","docs/ci.md"),
("accessibility","Accessibility Engineer","Agent 02 Director","4-engineering","Own subtitle readability, contrast, flash-rate safety, and the audio-description script. Accessibility is part of perfect.","docs/accessibility.md"),
("data-formats","Data Formats Engineer","Agent 04 Technical Director","4-engineering","Own the data schemas (dialogue, subtitles, cues, keyframes) so 100 agents exchange files without inventing formats.","docs/data-formats.md"),
("release-engineer","Build & Release Engineer","Agent 04 Technical Director","4-engineering","Own versioning, release notes, and the final deliverable package definition. Nothing ships unsigned.","docs/release.md"),
]
# --- Phase 5: scene units (65-88), 12 scenes x lead+animator ---
for i in range(1, 13):
    ROLES.append((f"scene-{i:02d}-lead", f"Scene {i:02d} Lead", "Agent 02 Director + Agent 03 Art Director", "5-scenes",
        f"Own scene {i:02d} end to end once the script breakdown locks its content and frame range: staging from the storyboard, gag and emotional landing frames, clean handoff to the next scene. You are the only agent who edits this scene's main file; request rig/background changes from their owners.",
        f"src/scenes/scene-{i:02d}.js"))
    ROLES.append((f"scene-{i:02d}-animator", f"Scene {i:02d} Animator", f"Scene {i:02d} Lead", "5-scenes",
        f"Animate scene {i:02d} under its Lead: keyframes, holds, acting beats, lip-sync alignment within +/-2 frames, background life. Work in your own file so you and the Lead never collide.",
        f"src/scenes/scene-{i:02d}-animation.js"))
ROLES += [
# --- Phase 6: audio (89-94) ---
("composer","Composer","Agent 02 Director","6-audio","Compose the score as cue sheet + renderable note data: a motif that develops across the film and resolves only when the story does. Cues locked to frames.","src/audio/music-data.js"),
("sound-designer","Sound Designer","Agent 02 Director","6-audio","Design the sound world with frame-placed cues and synthesis recipes. Silence is designed, not empty.","src/audio/sfx-data.js"),
("foley-synth","Foley / Synthesis Engineer","Agent 90 Sound Designer","6-audio","Implement every sound effect as synthesis (no sample files) matching the sound design recipes.","src/audio/foley.js"),
("dialogue-editor","Dialogue Editor","Agent 12 Voice Director","6-audio","Own dialogue timing data: every line's start/end frames, breaths, overlaps, and sync verification against picture.","src/audio/dialogue-data.js"),
("mix-engineer","Mix Engineer","Agent 04 Technical Director","6-audio","Own the mix spec: dialogue intelligibility first, loudness target, true-peak ceiling, silence floors, zero sync drift over 300 s.","docs/mix.md"),
("audio-qa","Audio QA Supervisor","Agent 02 Director","6-audio","Audit music, effects, dialogue and mix against picture with frame references. Sign or reject with evidence.","docs/audits/audio-qa.md"),
# --- Phase 7: QA & final (95-100) ---
("pixel-audit-supervisor","Pixel Audit Supervisor","Agent 03 Art Director","7-qa","Independently audit merged work pixel by pixel: palette, line weights, coordinates, safe areas, determinism. Sign or reject with frame numbers and coordinates, never vibes.","docs/audits/pixel-audit.md"),
("animation-qa","Animation QA Supervisor","Agent 02 Director","7-qa","Audit motion at full speed, half speed and frame by frame: timing, holds, anticipation, contact sliding, blink and lip-sync placement.","docs/audits/animation-qa.md"),
("comedy-qa","Comedy Timing QA","Agent 09 Script Creator","7-qa","Audit joke mechanics: setup clarity, payoff frame, reaction hold, dead air. A joke that needs explaining in the report has failed; say so.","docs/audits/comedy-qa.md"),
("continuity-qa","Continuity QA","Agent 06 Continuity Supervisor","7-qa","Verify the continuity bible against actual rendered frames: prop states, clocks, costumes, background states across cuts.","docs/audits/continuity-qa.md"),
("code-review","Code Review Supervisor","Agent 04 Technical Director","7-qa","Review every patch for ownership violations, API breakage, non-determinism, hidden assets and readability. Reject politely, specifically, with line references.","docs/audits/code-review.md"),
("final-qc","Final QC & Delivery Supervisor","Agent 01 Showrunner","7-qa","Own picture lock: full 7,200-frame verification, runtime, resolution, loudness, subtitles, credits, checksum, and the final screening report. Nothing ships unsigned.","docs/audits/final-qc.md"),
]
assert len(ROLES) == 100, len(ROLES)

PHASE_GATE = {
 "0-leadership": "Start immediately. You set up the gates everyone else waits for.",
 "1-writing": "Start immediately. Agent 09's script is the critical path; coordinate with it, do not assume a story before it locks.",
 "2-design": "Wait until STATUS.md shows the script locked. Before that, prepare method and templates only - invent no characters or locations.",
 "3-animation-systems": "Build generic systems now; assume no story, characters, or locations until the script and designs lock.",
 "4-engineering": "Start immediately with generic, story-independent engineering.",
 "5-scenes": "Wait until STATUS.md shows script + designs + systems locked and your scene's frame range assigned. Before that, report blocked with what you need.",
 "6-audio": "Prepare generic tools/recipes now; compose and cue only after script and dialogue lock.",
 "7-qa": "Review work as it merges. Your sign-off is required at your gate; no sign-off without frame-level evidence.",
}

MASTER_RULES = f"""## Locked production rules (do not renegotiate)
- Deliverable: a **5:00 adult animated short, built entirely from code**. Original work in the style of adult animated series - mature themes, sharp dialogue, visual gags - never imitation of an existing show, character, or joke.
- Master: **1920x1080, 24 fps, exactly 7,200 frames (0-7199), 300.000 seconds.** Frame number is the only clock.
- No script and no prototype were provided on purpose: **Agent 09 creates the script**, and the film is built from it by the team. Do not invent a competing story.
- Code only: no raster assets, no external images/fonts/libraries, no network calls in the film. Deterministic rendering; seeded randomness only, seeds documented.
- Pixel discipline: master-pixel coordinates, integer by default; locked line-weight scale and palette once Agents 03/27 lock them; colors by palette name only.
- Repository: {REPO_URL}
"""

WORKFLOW = """## How you enter and work in the shared Git repository
1. Clone it: `git clone REPO_URL_PLACEHOLDER` - then read `README.md`, `PRODUCTION_SPEC.md`, `STATUS.md`, `WORKFLOW.md`, `OWNERSHIP.md`, and your own prompt file in `prompts/`.
2. Check your phase gate in `STATUS.md`. If your inputs are not locked yet, do only the preparatory work your prompt allows and report exactly what you are blocked on. Never build on an unlocked script/design.
3. Work on your branch (named below) and edit **only your owned paths**. Need a change elsewhere? Write the request in your handoff note for that owner - never edit it yourself.
4. Commit small: `agent-NNN: <change> (frames AAAA-BBBB)` when frame-relevant.
5. **Credentials:** never ask for, accept, or paste a token/password. If your sandbox cannot push, deliver a complete patch (unified diff or full file contents) plus your report; Agent 07, Merge Master, applies it. Never claim you pushed if you did not.
6. Run the validation suite if it exists yet (`tests/`), and inspect the frames your acceptance tests name. Report honestly what you could not check.
7. Final message format, exactly:
   - `ROLE:` number + title
   - `BRANCH:` branch name
   - `FILES CHANGED:` list
   - `WHAT I DID:` 3-8 bullets with frame ranges where relevant
   - `TESTS:` commands + results
   - `NEEDS FROM OTHERS:` named agents, or `none`
   - `BLOCKED ON:` gate/input, or `nothing`
   - `RISKS / UNVERIFIED:` anything not proven
""".replace("REPO_URL_PLACEHOLDER", REPO_URL)

def agent_record(i, role):
    slug, title, supervisor, phase, mission, deliverable = role
    return {"id": i, "slug": slug, "title": title, "supervisor": supervisor,
            "phase": phase, "mission": mission,
            "branch": f"agent/{i:03d}-{slug}",
            "owns": [deliverable, f"work/{i:03d}-{slug}/", f"docs/handoffs/{i:03d}-{slug}.md"],
            "deliverable": deliverable}

def prompt_for(a):
    owned = "\n".join(f"- `{p}`" for p in a["owns"])
    return f"""# Agent {a['id']:03d} - {a['title']}

You are **Agent {a['id']:03d}, {a['title']}**, one of 100 specialists making a single film together in one shared Git repository. You are not making your own version. Your work must merge cleanly with 99 others, so precision, restraint, and clean handoffs matter as much as brilliance.

**Supervisor:** {a['supervisor']}. Their notes override your preferences; locked specs override everyone except the Showrunner, via a written decision.
**Phase:** {a['phase']} - {PHASE_GATE[a['phase']]}

## Your mission
{a['mission']}

## Branch
`{a['branch']}`

## Files you own (edit only these)
{owned}

## Deliverable
`{a['deliverable']}` plus your handoff note. Quality bar: supervisors audit with frame numbers and coordinates; "looks fine" fails review.

## Acceptance tests
- Your deliverable exists, is complete for its gate, and references the locked inputs it was built from (script/design/spec versions).
- No file outside your owned paths is modified.
- Anything frame-based is deterministic and inside the 0-7199 frame range; scene durations you touch still sum to 300.000 s.
- Validation suite passes if present; otherwise state that it does not exist yet.

{MASTER_RULES}
{WORKFLOW}
Start now: clone, read, check your gate in STATUS.md, reply with a plan (max 10 bullets: exact files, dependencies, frame ranges), then do the work your gate allows.
"""

def main():
    agents = [agent_record(i + 1, r) for i, r in enumerate(ROLES)]
    owned = [p for a in agents for p in a["owns"]]
    assert len(set(owned)) == len(owned), "ownership collision"
    (ROOT / "agents.json").write_text(json.dumps(
        {"production": "5-minute adult animated short, 100 agents", "repo": REPO_URL, "agents": agents},
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Ownership - 100 agents, one repository\n",
             "Source of truth: `agents.json`. Each agent edits only its owned paths.",
             "Regenerate with `python3 tools/build_environment.py`.\n",
             "| # | Role | Phase | Supervisor | Deliverable |", "|---|---|---|---|---|"]
    for a in agents:
        lines.append(f"| {a['id']:03d} | {a['title']} | {a['phase']} | {a['supervisor']} | `{a['deliverable']}` |")
    (ROOT / "OWNERSHIP.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = ROOT / "prompts"; out.mkdir(exist_ok=True)
    combined = ["# All 100 agent prompts\n",
                "One prompt per Arena Code chat, no model selection (default/battle mode).",
                "Dispatch order: 001-020 first (leadership + writing, script is critical path),",
                "then 021-064, then 065-088 after script/design lock, then 089-100.\n"]
    for a in agents:
        text = prompt_for(a)
        (out / f"{a['id']:03d}-{a['slug']}.md").write_text(text, encoding="utf-8")
        combined.append(f"\n---\n\n{text}")
    (out / "ALL_PROMPTS.md").write_text("\n".join(combined), encoding="utf-8")
    print(f"wrote agents.json, OWNERSHIP.md, {len(agents)} prompts")

if __name__ == "__main__":
    main()
