# Ownership - 100 agents, one repository

Source of truth: `agents.json`. Each agent edits only its owned paths.
Regenerate with `python3 tools/build_environment.py`.

| # | Role | Phase | Supervisor | Deliverable |
|---|---|---|---|---|
| 001 | Showrunner | 0-leadership | the human producer | `docs/decisions.md` |
| 002 | Director | 0-leadership | Agent 01 Showrunner | `docs/shot-list.md` |
| 003 | Art Director | 0-leadership | Agent 01 Showrunner | `docs/art-direction.md` |
| 004 | Technical Director | 0-leadership | Agent 01 Showrunner | `docs/architecture.md` |
| 005 | Production Manager | 0-leadership | Agent 01 Showrunner | `STATUS.md` |
| 006 | Continuity Supervisor | 0-leadership | Agent 02 Director | `docs/continuity.md` |
| 007 | Merge Master / Git Integrator | 0-leadership | Agent 01 Showrunner | `docs/merge-log.md` |
| 008 | Pipeline Supervisor | 0-leadership | Agent 04 Technical Director | `docs/pipeline.md` |
| 009 | Script Creator | 1-writing | Agent 01 Showrunner | `script/SCRIPT.md` |
| 010 | Story Editor | 1-writing | Agent 01 Showrunner | `script/story-notes.md` |
| 011 | Dialogue Writer | 1-writing | Agent 09 Script Creator | `script/dialogue.md` |
| 012 | Gag / Punch-Up Writer | 1-writing | Agent 09 Script Creator | `script/gags.md` |
| 013 | Character Bible Writer | 1-writing | Agent 09 Script Creator | `script/characters.md` |
| 014 | World Bible Writer | 1-writing | Agent 09 Script Creator | `script/world.md` |
| 015 | Storyboard Artist | 1-writing | Agent 02 Director | `docs/storyboard.md` |
| 016 | Animatic & Timing Editor | 1-writing | Agent 02 Director | `docs/timing.md` |
| 017 | Script QA | 1-writing | Agent 01 Showrunner | `docs/audits/script-qa.md` |
| 018 | Originality & Sensitivity Check | 1-writing | Agent 01 Showrunner | `docs/audits/originality.md` |
| 019 | Subtitle Writer | 1-writing | Agent 11 Dialogue Writer | `script/subtitles.md` |
| 020 | Voice Director & Casting | 1-writing | Agent 09 Script Creator | `script/voice-direction.md` |
| 021 | Lead Character Designer | 2-design | Agent 03 Art Director | `design/protagonist.md` |
| 022 | Supporting Cast Designer | 2-design | Agent 03 Art Director | `design/supporting-cast.md` |
| 023 | Antagonist / Foil Designer | 2-design | Agent 03 Art Director | `design/antagonist.md` |
| 024 | Background & Crowd Designer | 2-design | Agent 03 Art Director | `design/crowd.md` |
| 025 | Main Location Background Designer | 2-design | Agent 03 Art Director | `design/bg-main.md` |
| 026 | Secondary Locations Designer | 2-design | Agent 03 Art Director | `design/bg-secondary.md` |
| 027 | Exteriors & Establishing Designer | 2-design | Agent 03 Art Director | `design/bg-exteriors.md` |
| 028 | Color Script Artist | 2-design | Agent 03 Art Director | `design/color-script.md` |
| 029 | Palette Owner | 2-design | Agent 03 Art Director | `src/palette.js` |
| 030 | Props Designer | 2-design | Agent 03 Art Director | `design/props.md` |
| 031 | Costume Designer | 2-design | Agent 03 Art Director | `design/costumes.md` |
| 032 | Typography & Titles Designer | 2-design | Agent 03 Art Director | `design/typography.md` |
| 033 | FX Designer | 2-design | Agent 03 Art Director | `design/fx.md` |
| 034 | Lighting Designer | 2-design | Agent 03 Art Director | `design/lighting.md` |
| 035 | Style Guide Editor | 2-design | Agent 03 Art Director | `design/style-guide.md` |
| 036 | Design QA Supervisor | 2-design | Agent 03 Art Director | `docs/audits/design-qa.md` |
| 037 | Rig Lead | 3-animation-systems | Agent 04 Technical Director | `src/rigs/README.md` |
| 038 | Protagonist Rig Engineer | 3-animation-systems | Agent 37 Rig Lead | `src/rigs/protagonist.js` |
| 039 | Cast Rig Engineer | 3-animation-systems | Agent 37 Rig Lead | `src/rigs/cast.js` |
| 040 | Facial Acting & Eyes | 3-animation-systems | Agent 02 Director | `src/rigs/faces.js` |
| 041 | Lip Sync Engineer | 3-animation-systems | Agent 37 Rig Lead | `src/rigs/mouths.js` |
| 042 | Walk Cycles & Body Mechanics | 3-animation-systems | Agent 02 Director | `src/rigs/motion.js` |
| 043 | Acting Supervisor | 3-animation-systems | Agent 02 Director | `docs/audits/acting.md` |
| 044 | Camera & Composition | 3-animation-systems | Agent 02 Director | `src/camera.js` |
| 045 | Transitions & Match Cuts | 3-animation-systems | Agent 02 Director | `src/transitions.js` |
| 046 | Timing Charts & Easing | 3-animation-systems | Agent 04 Technical Director | `src/easing.js` |
| 047 | Cleanup & Line Quality | 3-animation-systems | Agent 03 Art Director | `docs/cleanup.md` |
| 048 | Inbetween & Motion QA Tools | 3-animation-systems | Agent 37 Rig Lead | `tools/motion-qa.md` |
| 049 | Compositing & Layer Order | 3-animation-systems | Agent 04 Technical Director | `docs/compositing.md` |
| 050 | FX Engineer | 3-animation-systems | Agent 04 Technical Director | `src/fx.js` |
| 051 | Lighting Engineer | 3-animation-systems | Agent 04 Technical Director | `src/lighting.js` |
| 052 | Pixel Audit Tools Engineer | 3-animation-systems | Agent 04 Technical Director | `tools/pixel-audit.md` |
| 053 | Engine Architect | 4-engineering | Agent 04 Technical Director | `src/engine.js` |
| 054 | Timeline & Deterministic Clock | 4-engineering | Agent 04 Technical Director | `src/timeline.js` |
| 055 | Renderer Engineer | 4-engineering | Agent 53 Engine Architect | `src/renderer.js` |
| 056 | Scene Registry Engineer | 4-engineering | Agent 53 Engine Architect | `src/scenes/README.md` |
| 057 | Audio Engine Engineer | 4-engineering | Agent 04 Technical Director | `src/audio/engine.js` |
| 058 | Export & Delivery Engineer | 4-engineering | Agent 04 Technical Director | `tools/export.md` |
| 059 | Performance Engineer | 4-engineering | Agent 53 Engine Architect | `docs/performance.md` |
| 060 | Test Engineer | 4-engineering | Agent 04 Technical Director | `tests/README.md` |
| 061 | CI / Automation Engineer | 4-engineering | Agent 58 Test Engineer | `docs/ci.md` |
| 062 | Accessibility Engineer | 4-engineering | Agent 02 Director | `docs/accessibility.md` |
| 063 | Data Formats Engineer | 4-engineering | Agent 04 Technical Director | `docs/data-formats.md` |
| 064 | Build & Release Engineer | 4-engineering | Agent 04 Technical Director | `docs/release.md` |
| 065 | Scene 01 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-01.js` |
| 066 | Scene 01 Animator | 5-scenes | Scene 01 Lead | `src/scenes/scene-01-animation.js` |
| 067 | Scene 02 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-02.js` |
| 068 | Scene 02 Animator | 5-scenes | Scene 02 Lead | `src/scenes/scene-02-animation.js` |
| 069 | Scene 03 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-03.js` |
| 070 | Scene 03 Animator | 5-scenes | Scene 03 Lead | `src/scenes/scene-03-animation.js` |
| 071 | Scene 04 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-04.js` |
| 072 | Scene 04 Animator | 5-scenes | Scene 04 Lead | `src/scenes/scene-04-animation.js` |
| 073 | Scene 05 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-05.js` |
| 074 | Scene 05 Animator | 5-scenes | Scene 05 Lead | `src/scenes/scene-05-animation.js` |
| 075 | Scene 06 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-06.js` |
| 076 | Scene 06 Animator | 5-scenes | Scene 06 Lead | `src/scenes/scene-06-animation.js` |
| 077 | Scene 07 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-07.js` |
| 078 | Scene 07 Animator | 5-scenes | Scene 07 Lead | `src/scenes/scene-07-animation.js` |
| 079 | Scene 08 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-08.js` |
| 080 | Scene 08 Animator | 5-scenes | Scene 08 Lead | `src/scenes/scene-08-animation.js` |
| 081 | Scene 09 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-09.js` |
| 082 | Scene 09 Animator | 5-scenes | Scene 09 Lead | `src/scenes/scene-09-animation.js` |
| 083 | Scene 10 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-10.js` |
| 084 | Scene 10 Animator | 5-scenes | Scene 10 Lead | `src/scenes/scene-10-animation.js` |
| 085 | Scene 11 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-11.js` |
| 086 | Scene 11 Animator | 5-scenes | Scene 11 Lead | `src/scenes/scene-11-animation.js` |
| 087 | Scene 12 Lead | 5-scenes | Agent 02 Director + Agent 03 Art Director | `src/scenes/scene-12.js` |
| 088 | Scene 12 Animator | 5-scenes | Scene 12 Lead | `src/scenes/scene-12-animation.js` |
| 089 | Composer | 6-audio | Agent 02 Director | `src/audio/music-data.js` |
| 090 | Sound Designer | 6-audio | Agent 02 Director | `src/audio/sfx-data.js` |
| 091 | Foley / Synthesis Engineer | 6-audio | Agent 90 Sound Designer | `src/audio/foley.js` |
| 092 | Dialogue Editor | 6-audio | Agent 12 Voice Director | `src/audio/dialogue-data.js` |
| 093 | Mix Engineer | 6-audio | Agent 04 Technical Director | `docs/mix.md` |
| 094 | Audio QA Supervisor | 6-audio | Agent 02 Director | `docs/audits/audio-qa.md` |
| 095 | Pixel Audit Supervisor | 7-qa | Agent 03 Art Director | `docs/audits/pixel-audit.md` |
| 096 | Animation QA Supervisor | 7-qa | Agent 02 Director | `docs/audits/animation-qa.md` |
| 097 | Comedy Timing QA | 7-qa | Agent 09 Script Creator | `docs/audits/comedy-qa.md` |
| 098 | Continuity QA | 7-qa | Agent 06 Continuity Supervisor | `docs/audits/continuity-qa.md` |
| 099 | Code Review Supervisor | 7-qa | Agent 04 Technical Director | `docs/audits/code-review.md` |
| 100 | Final QC & Delivery Supervisor | 7-qa | Agent 01 Showrunner | `docs/audits/final-qc.md` |
