# Production Specification (locked format; story intentionally open)

## Deliverable
One adult animated short: **5:00 exactly**, made **entirely from code**, original in the style of adult animated series — mature themes, sharp dialogue, visual gags, emotional honesty. Not explicit content, not imitation of any existing show/character/joke.

## Master
- 1920×1080, 24 fps, 7,200 frames (0–7199), 300.000 seconds.
- Frame number is the only clock: `t = frame / 24`. No wall-clock time in render code.
- Scene breakdown comes from the locked script (Agent 009) and must sum to exactly 300.000 s.

## Rendering rules
- Vector/code drawing only. No raster assets, external fonts, libraries, or network calls.
- Master-pixel coordinates, integer by default; sub-pixel only with written justification.
- Line weights and palette lock at design gate (Agents 003/027); after that, colors by palette name only, no raw hex elsewhere.
- Deterministic: rendering frame N twice is byte-identical. Seeded randomness only, seeds documented. Any frame renders standalone.

## Story rules (for Agent 009 and the writing team)
- Small cast, few locations, strong silhouettes — producible in code by 100 agents.
- Every scene changes the protagonist's situation or understanding.
- Visual gags read with sound off; emotional beats land with jokes removed.
- Dialogue fits its frame windows at natural speech rate; language/subtitle pair locked by Showrunner + Script Creator and recorded in `docs/decisions.md`.

## Definition of perfect
Verified, not vibes: every frame accounted for, palette/line discipline audited, jokes timed to the frame, continuity tracked, lip-sync within ±2 frames, loudness/sync checked, every supervisor sign-off present in `docs/audits/`, final QC signed by Agent 100.
