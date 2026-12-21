# "Every Lie = +1 Inch" — Block Clips (@BlockClips_123)

**Format:** vertical 9:16 (720×1280, 30 fps) blocky/Roblox-style 3D animation Short
**Narration:** English, single male narrator — calm, story-telling, deadpan-funny (voice-02)
**Final length:** 20.2 s · 55 words of narration · 7 shots · a new camera beat every ~1.2–2 s

## Theme & hook (first 3 seconds)
A rule stated in one line over an arresting visual: a kid standing in class next to his desk with a
book, low camera, glitch-cut in — *"In this school, every lie makes you grow one inch."* On the word
"inch" a red **+1 INCH** stamp slams in and the camera punches.

## Loop & comment prompt
- **Loop:** the last line (*"Wait… what?"*) glitch-cuts straight back into *"In this school…"* — the
  video restarts on the same rule line, so the twist (he grew when he said "Me too.") is re-read as
  the setup for the next viewing.
- **Pinned comment:** *"He said 'Me too'… and GREW. So was he lying? 😳👇"*
- **Second bait (community tab / caption):** *"What would YOU lie about first? 😂"*

## Title & tags
`Every Lie = +1 Inch 😳 #shorts #roblox`
Alt title: `Never Lie In This School 😱 #shorts #roblox`
Tags: `#shorts #roblox #robloxstory #school #storytime #plotstiwist #comedy`

## Shot-by-shot script (lines = captions = VO, cut on the word)

| # | Time | Caption / VO | Set | Visual & camera | SFX / FX |
|---|---|---|---|---|---|
| 1 | 0.00–3.66 | "In this school," / "every lie makes you" / "**grow one inch.**" | Classroom | Hero beside desks, low push-in, glitch cut-in; `talk` → `nod` → `cheer` jump on "inch" | cut tick, punch (swish), impact shake, stamp **+1 INCH**, boing |
| 2 | 3.66–7.24 | "Homework's done?" / "Yep." / "**Grow.**" | Classroom | Teacher (angry, pointing) + hero; whip-pan onto hero on "Yep."; hero pops up, classmates react (`shock`, `laugh`) | whip whoosh, punch, boing, stamp **LIAR +1** |
| 3 | 7.24–10.13 | "Who ate the cookies?" / "Not me." / "**Grow.**" | Living room | Mom (sus, holding cup) + hero; push-in, hero shakes on "Not me.", mom goes `shock` on "Grow." | punch, impact, boing, stamp **LIAR +1** |
| 4 | 10.13–13.34 | "Mom said," / "\"I'm not mad.\"" / "**Grow.**" | Living room | Same pair, camera pulls back so the growth reads; mom facepalms on "Grow." | punch, impact, boing, stamp **MOM +1** |
| 5 | 13.34–16.59 | "Then my crush said," / "\"I like you.\"" / "…Nothing." | Plaza | Crush + hero in cowboys, whip-in; heart + sparkle pop over her; on "…Nothing." punch + "dots" icon over hero | whip whoosh, pop, sparkle, punch |
| 6 | 16.59–18.77 | "So I said," / "\"Me too.\"" / "**Grow.**" | Plaza | Same pair, she waves; hero cheers and the stamp drops — he grew | punch, impact shake, boing, stamp **+1 INCH**, sparkle |
| 7 | 18.77–20.17 | "Wait…" / "**what?**" | Classroom | Glitch cut-in back to the classroom; medium shot, then crash-zoom onto his shocked face with "!?" icon | glitch, crash whoosh + impact, stamp **+1 INCH** |

## Improvements applied (vs. the old workflow)
- **Tight length:** 20.2 s and 55 words (old example was ~30–60 s); no intro, no filler, no "Today in Roblox…".
- **Hook in the first 2–3 s:** the rule is stated over a low-angle push-in with a glitch cut-in, a camera
  punch and a `+1 INCH` stamp — no setup before the conflict.
- **Visual momentum:** 7 shots in 20 s, each with its own camera move (push, whip, pull, crash zoom),
  expression changes on every line, and one stamp / icon / sparkle per beat.
- **Expressive VO:** calm male story-teller voice; captions are the same words, chunked 1–3 words,
  with the hinge word highlighted in yellow on every beat.
- **Punchy SFX:** boom-boing on every growth, whip whooshes on pans, glitch cuts, stamp slams, crash zoom.
- **Loop + comment bait:** last beat points back at the first line and a pinned question asks viewers
  to take a side on the twist.
- **Title under 60 chars** with `#shorts #roblox`.

## Rebuild commands
```bash
cd blocky-shorts
python3 scripts/bs.py align  ../projects/lie-inch     # timing from audio/vo.mp3
node    scripts/render.mjs check   ../projects/lie-inch
node    scripts/render.mjs preview ../projects/lie-inch
node    scripts/render.mjs frames  ../projects/lie-inch      # repeat until DONE
python3 scripts/bs.py mix    ../projects/lie-inch
python3 scripts/bs.py encode ../projects/lie-inch
```
