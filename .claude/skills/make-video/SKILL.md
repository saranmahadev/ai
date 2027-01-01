---
name: make-video
description: Make, revise or continue the narrated motion-graphics videos of this repository's topics. Use when asked to make the next video, make a video for a topic, change a video, its script, voice, look or sound, or ask how the videos are made or how far they are.
---

# Make a topic's video

Every topic in the vault gets one video, for learners on the site (ai.saranmahadev.in), with a copy on YouTube. You write the script, draw the scenes in code, generate the voice and render. No video-generating model and no paid service is involved.

Read `.video/STYLE.md` before writing anything: it holds the look, the storytelling and every correction the owner has made. All commands run in `.video/`; `<topic>` is an id from `PROGRESS.md`, such as `fundamentals/what-counts-as-ai`.

## Rules that do not bend

1. **The repository never holds a video.** No video, audio, model or render is committed, force-added or stored with Git LFS. They live in `.video/build/`, which git ignores, and `.githooks/pre-commit` refuses them. Commit only the script, scenes, kit, tools and documents.
2. **Every fact comes from the topic's notes.** If a video needs something the notes lack, say so and ask; do not add it. Never edit a note as part of a video.
3. **The owner approves each video** before it is marked approved, published, or put on the site or YouTube. Publishing always needs its own yes.
4. `AGENTS.md` still applies. A request to make a video approves new files in that topic's folder, additions to `kit/` and the change to `PROGRESS.md`; anything else needs asking.

## Steps

**0. Set up** (once per machine): `./setup.sh`. About 7 GB. Cloud machines are wiped between sessions, so run it again in each new one.

**1. Choose.** `node scripts/progress.mjs` prints the next topic. Mark it: `node scripts/progress.mjs <topic> making`.

**2. Read** every note of the topic (a topic folder holds several) and, for continuity, the script of the video before it. Look at the note's figures and bench: they are often the seed of the picture.

**3. Write `topics/<topic>/script.json`.** Copy the shape of `fundamentals/what-counts-as-ai`. Decide three things first: the one question, the one picture that carries the whole video, and how each scene shows something the previous one did not. Each line has an `id`, a `scene`, the spoken `text` and the `pause` after it. Use `say` when the voice needs a different spelling from the captions. Keep a line to one to three sentences.

**4. Draft without a voice:** `.venv/bin/python scripts/voice.py <topic> --draft` takes a second and gives estimated timings in `build/<topic>@draft`. Build and review the scenes there while the real voice is generated in the background: `.venv/bin/python scripts/voice.py <topic>` (about 5 times the length of the speech on a 4-core machine; finished lines are cached).

**5. Draw `topics/<topic>/scenes.js`.** One `scene("name", …)` per scene. Read `kit/kit.js` and `kit/icons.js` first and use them. Hang motion on spoken words with `s.at("line", "word")`, never on typed-in seconds, so a changed line or voice retimes itself. Compute numbers and curves in code; never draw a made-up one.

**6. Build and look:** `node scripts/build.mjs <topic>`, then `node scripts/stills.mjs <topic>`, and open every contact sheet it makes. Look at full-size stills (`--at=12.5,40`) wherever something is moving. Ask of each frame: is there one clear thing to look at, does it show what is being said, would it hold on a phone, is anything cramped, clipped, empty or dull? Fix and repeat. Expect three rounds or more.

**7. Check:** `node scripts/check.mjs <topic>` must say `ok`. Judge the HyperFrames findings under it one by one. Then read every number, name, date and quotation on screen and in the script against the notes.

**8. Render:** `node scripts/render.mjs <topic>` (about 4 times the video's length). Use `--draft` for a quick look at the motion. Take stills from the finished file, too.

**9. Hand over.** Send the mp4 to the owner with one line on what to judge, mark it `review`, commit the sources and push. You cannot hear the voice or watch the motion: say so, and name the moments worth their attention.

**10. After the owner answers,** fix what they ask. If the correction would apply to other videos, add it to `STYLE.md` under "Corrections" in the same commit. Then `node scripts/progress.mjs <topic> approved`.

## When something breaks

- *A download fails with 429 or stops:* run `./setup.sh` again; finished files are kept.
- *`"word" is not in line`:* the script changed. Fix the word in `scenes.js`.
- *`check by ear`:* the voice said something other than the script, usually a name or an abbreviation. Give that line a `say` spelling, or split it.
- *`render_cancelled_parent_exited`:* the renderer stops when the shell that started it exits, so `nohup … &` does not work. Use your tool's own background option.
- *A render finishes but is blank:* a script failed to load. HyperFrames reports success anyway; `check.mjs` and `render.mjs` catch it.
- *A 3D scene:* possible with Three.js drawn from the timeline, but about 12 times slower than real time without a GPU. Use it only when depth explains something, and vendor the library into the build.
