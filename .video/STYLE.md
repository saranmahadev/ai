# How the videos look, sound and tell a story

The aim: a learner understands one idea better from five minutes of this than from five minutes of reading, and wants the next one. The clarity of 3Blue1Brown, the craft of good motion graphics, and our own palette and voice. Do not copy another channel's characters, intro or manner.

## Story

- **One question, one picture.** Each video asks a single question in the first 15 seconds and answers it with one picture that keeps changing. In the first video the picture is a border around four machines.
- **Shape:** a puzzle the viewer can guess at → the obvious answer → where it breaks → the picture that fixes it → a worked example → the answer to the opening puzzle → the next question. Give the viewer a silent moment to think before the turn.
- **Show, then name.** The thing happens on screen before its term is spoken.
- **Compute something real.** The best scenes run the idea itself: a line fitted to the points on screen, words counted from the sentence on screen, pixels taken from the drawing. Find the one thing in the topic that can be.
- **Every scene earns its place** with a visual idea the last few videos have not used. A list of bullet points is not a scene. The toolkit is shared; layouts are not templates.
- **Length:** 3 to 7 minutes, whatever the idea needs. About 130 spoken words a minute.

## Words

- Spoken, plain English, short sentences. Explain to one curious friend. No "in this video", no "let's dive in", no hype, no jokes that need a culture.
- Text on screen is a label or a headline of at most six words. Never print the sentence being spoken: captions do that.
- Say only what the notes support. Keep their hedges ("people tend to", "usually").

## Look

- **Stage:** 1920 × 1080, 60 fps, dark. Colours come only from `kit/kit.js`: espresso ground, milk for what matters, browns for furniture.
- **Orange means "look here".** One orange thing at a time where possible. If everything is orange, nothing is.
- **Type:** Newsreader for titles and ideas (60 to 200), Inter for labels (36 or more), JetBrains Mono for code, numbers and dates. Nothing under 30. Nothing important in the outer 90 pixels.
- **Composition:** one focus, generous space, aligned edges. Fill the frame enough that it holds on a phone: main objects are 250 pixels or more. No frame stays empty for a second. Leave 60 pixels between a heading and what is under it, and never let a label touch a line.
- **Drawing:** flat shapes with a darker bottom edge, rounded corners, thick even lines. Objects are two browns lighter than the background furniture. No stock icons, no clip art, no emoji, no gradients anywhere (dark ones break into visible bands in video).
- **The orange dot** runs through every video: it points, chooses, travels and carries one scene into the next, and at the end it becomes the site's mark. Let it do a job; hide it when it has none.

## Motion

- Everything moves for a reason and lands on a spoken word. Things enter quickly and settle slowly (`power3.out`), leave faster than they came, and arrive one after another, not together.
- Keep objects and change them, rather than cutting to new ones: the viewer's eye already knows where they are.
- Something is on screen from the first word of a scene, and something changes at least every three seconds while the voice is talking.
- After something important, hold still for a beat. Two things moving at once compete.
- No spins, bounces for fun, flashes, camera shake or transition effects.

## Sound

- **Voice:** Qwen3-TTS, run here. Male: `Aiden` (the owner loved it). Female: `claire`, a designed voice in `voices/` *(provisional: the owner is choosing between claire, ava, maya, nora and isla)*. Not `Serena`: the owner found her unnatural. One narrator per video, alternating from one video to the next. Use only voices native to the language, and do not stretch speech to fit a pace.
- **Bed and effects** are synthesised by `scripts/sound.py`, so there is no music licence. They stay well under the voice. Few effects: something lands, something good appears, something is refused, something large moves.

## Corrections

What the owner has asked for after watching. Each applies to every later video. Newest last.

- The repository never holds a video.
- Every new video must be faster to make than the last, without losing quality: put what was learned into the tools (`LEARNINGS.md`).
- The female voice must sound natural: Serena is out.
