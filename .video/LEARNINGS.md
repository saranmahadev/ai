# What the videos have taught us

Each video should be quicker to make and better than the one before. This file is how: it says where the time went and what was changed because of it. Read the table and the last few entries before starting a video.

**A learning is not finished when it is written here.** It is finished when it cannot happen again. Put each one in the strongest place it fits, and name that place in its entry:

1. a **tool** does it by itself, or a **check** refuses it (`scripts/`)
2. the **kit** makes the right way the easy way (`kit/`)
3. the **style guide** or the **skill** says it, when only judgement can apply it

Keep this file short. When an entry has held for several videos and lives in a tool, delete it.

## Where the time went

Minutes on a 4-core cloud machine without a GPU. "Total" runs from marking the topic `making` to the last render. Written by `node scripts/retro.mjs <topic>`.

| Topic | Length | Total | Voice | Builds | Renders, minutes |
| --- | --- | --- | --- | --- | --- |
| `fundamentals/what-counts-as-ai` (by hand, tools not yet built) | 4:55 | about 180 | 37 | 10 | 3, 42 |
| `fundamentals/ai-ml-dl-and-generative-ai` | 4:33 | 25 | 5 | 6 | 4, 8 |

## Entries

### Video 1, What Counts as AI

- *Voice took 37 minutes, one line at a time.* All lines are now recorded as one batch in half precision, faster than real time. → `voice.py`
- *Half the lines were rushed and were only noticed at the end.* Pace is measured on every take; rushed or wrong lines are recorded again together. → `voice.py`
- *One flaw in the background cost a second 19-minute render.* The film is cut into two-second pieces named after their exact pictures; only changed pieces are drawn. A full render takes about 4 minutes, a fix about 1. → `render.mjs`
- *A drifting background and a pulsing hidden dot made every frame new.* The background stands still, so a held picture is drawn once. → `kit.js`
- *Dark gradients broke into coloured rings in the video.* No gradients. → `kit.js`, `STYLE.md`
- *Two half-faded scenes on top of each other looked muddy.* One scene clears before the next arrives. → `kit.js`
- *A label that sounded good was wrong for one of the things it covered* ("anything that plans" around a spam filter). Read every label against everything it points at. → `SKILL.md`, step 6
- *Scenes opened empty while the voice was already talking.* Something must be there from the first word. → `check.mjs`, `STYLE.md`

### Video 2, AI, ML, DL and Generative AI

- *One line that never stopped talking held its whole batch for over six minutes.* Recordings are capped at a slow reading of the longest line. → `voice.py`
- *The camera landed off-centre, because the animation library moves a scaled group by its own rules.* `camera` and `pose` write the position themselves. → `kit.js`
- *Two stretches stood still while the voice talked, and the warning was waved through twice.* Stillness over 3.5 seconds and labels gone too soon now stop the render. → `check.mjs`
- *Headings touched tall objects, and labels touched lines, and no check sees it.* Leave 60 pixels between a heading and what is under it, and look for touching edges in every still. → `STYLE.md`
- *A strip of consecutive frames showed what single stills hid:* ticks on top of a card, a room waiting empty. Always take one at each transformation. → `SKILL.md`, step 8
- *Drawing straight from real things (pixels sampled from the drawing, word counts from a sentence, a fitted line) gave the best scenes.* Look for the one thing in the topic that can really be computed. → `STYLE.md`
- *The owner found the female voice unnatural.* Serena is natively a Chinese speaker; her words passed the per-line check but blurred in the finished film. Voices are now designed as native speakers and kept as small text files, and a new one is auditioned on real lines before a film is made. → `design_voice.py`, `voices/`, `STYLE.md`
- *Slowing speech by up to 16% to reach a pace made it less human.* Designed voices keep their own rhythm. → `voice.py`
- *Changing the narrator cost no drawing at all,* because every motion hangs on a word. Never time a scene in seconds. → `SKILL.md`, step 5
