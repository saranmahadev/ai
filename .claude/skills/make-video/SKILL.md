---
name: make-video
description: Make, revise or continue the narrated motion-graphics videos of this repository's topics. Use when asked to make the next video, make a video for a topic, change a video, its script, voice, look or sound, or ask how the videos are made or how far they are.
---

# Make a topic's video

Every topic in the vault gets one video, for learners on the site (ai.saranmahadev.in), with a copy on YouTube. You write the script, draw the scenes in code, generate the voice and render. No video-generating model and no paid service is involved.

Read `.video/STYLE.md` and `.video/LEARNINGS.md` before writing anything: the first holds the look, the storytelling and every correction the owner has made, the second what earlier videos cost and taught. All commands run in `.video/`; `<topic>` is an id from `PROGRESS.md`, such as `fundamentals/what-counts-as-ai`.

## Rules that do not bend

1. **The repository never holds a video.** No video, audio, model or render is committed, force-added or stored with Git LFS. They live in `.video/build/`, which git ignores, and `.githooks/pre-commit` refuses them. Commit only the script, scenes, kit, tools and documents.
2. **Every fact comes from the topic's notes.** If a video needs something the notes lack, say so and ask; do not add it. Never edit a note as part of a video.
3. **The owner approves each video** before it is marked approved, published, or put on the site or YouTube. Publishing always needs its own yes.
4. `AGENTS.md` still applies. A request to make a video approves new files in that topic's folder, additions to `kit/` and the change to `PROGRESS.md`; anything else needs asking.

## Steps

**0. Set up** (once per machine): `./setup.sh`. About 11 GB. Cloud machines are wiped between sessions, so run it again in each new one.

**1. Choose.** `node scripts/progress.mjs` prints the next topic. Mark it: `node scripts/progress.mjs <topic> making`.

**2. Read** every note of the topic (a topic folder holds several) and, for continuity, the script of the video before it. Look at the note's figures and bench: they are often the seed of the picture.

**3. Write `topics/<topic>/script.json`.** Copy the shape of `fundamentals/what-counts-as-ai`. Decide three things first: the one question, the one picture that carries the whole video, and how each scene shows something the previous one did not. Each line has an `id`, a `scene`, the spoken `text` and the `pause` after it. Use `say` when the voice needs a different spelling from the captions. Keep a line to one to three sentences.

**4. Start the voice at once,** in the background, before drawing: `.venv/bin/python scripts/voice.py <topic>` (a few minutes; every line is recorded in one batch). Settle the script first: a changed line is recorded again, a changed pause is free.

**5. Draw `topics/<topic>/scenes.js`.** One `scene("name", …)` per scene. Read `kit/kit.js` and `kit/icons.js` first and use them: `camera`, `pose`, `network`, `border`, `type`, `drive` and the rest. Hang motion on spoken words with `s.at("line", "word")`, never on typed-in seconds, so a changed line or voice retimes itself. Compute numbers and curves in code; if a chart is only a sketch, say so on it. An object a second video needs moves into the kit.

**6. Look, in few and full rounds:** `node scripts/make.mjs <topic>` builds, checks and makes every still in about a minute with silent timings; add `--voice` once the recording is done. Open all the contact sheets, write down *everything* wrong, fix it all, then run it once more. Two or three rounds are enough; do not run it after every small edit. Ask of each frame: is there one clear thing to look at, does it show what is being said, is every label true of everything it points at, would it hold on a phone, is anything cramped, clipped, touching, empty or dull?

**7. Check.** `to fix` must be empty. Judge the HyperFrames findings one by one: fix `dead_stretch` and `line_unread`. Then read every number, name, date and quotation on screen and in the script against the notes.

**8. Render:** `node scripts/make.mjs <topic> --film` (about 4 minutes the first time, 1 after a small fix, because only changed two-second pieces are drawn). Take a strip of consecutive frames from the finished file wherever the camera moves or one thing becomes another.

**9. Hand over and learn,** in this order: send the mp4 to the owner with one line on what to judge (you cannot hear the voice or watch the motion: say so, and name the moments worth their attention); mark it `review`; run `node scripts/retro.mjs <topic>`; then **write this video's entries in `LEARNINGS.md` and make each one real in a tool, a check, the kit or the style guide**. Commit the sources and the learnings together and push. A video without this step is not finished.

**10. After the owner answers,** fix what they ask. If the correction would apply to other videos, add it to `STYLE.md` under "Corrections" in the same commit. Then `node scripts/progress.mjs <topic> approved`.

## When something breaks

- *The owner wants another voice:* `scripts/design_voice.py` makes one from a description (`./setup.sh design` first). Send short samples of real lines before voicing a film.
- *A download fails with 429 or stops:* run `./setup.sh` again; finished files are kept.
- *`"word" is not in line`:* the script changed. Fix the word in `scenes.js`.
- *`check by ear`:* the voice said something other than the script, usually a name or an abbreviation. Give that line a `say` spelling, or split it.
- *`render_cancelled_parent_exited`:* only with `--hyperframes`, the slower engine for machines without chrome-headless-shell. It stops when the shell that started it exits, so `nohup … &` does not work. Use your tool's own background option.
- *A render finishes but is blank:* a script failed to load. `build.mjs` and `render.mjs` refuse it.
- *A 3D scene:* possible with Three.js drawn from the timeline, but about 12 times slower than real time without a GPU. Use it only when depth explains something, and vendor the library into the build.
