The agent sees **screenshots** and controls mouse and keyboard, so it can use any program, slowly and with more room for error.

**You need:** [[Web-Browsing Agents]] and [[Deep Learning Across Modalities]].

## Why use the screen at all

Many programs offer no API. The screen, mouse and keyboard work with all of them, which is the attraction. The cost is that the agent must see correctly, locate precisely and act in the right order, and any of the three can fail.

## Grounding: from words to coordinates

The screenshot is often resized before the model sees it, so its answer must be mapped back:

```python
screen, seen_by_model = (2560, 1440), (1280, 720)
def to_screen(x, y):
    return round(x * screen[0] / seen_by_model[0]), round(y * screen[1] / seen_by_model[1])

button = (600, 350, 640, 370)                      # left, top, right, bottom as the model sees it
centre = ((button[0] + button[2]) // 2, (button[1] + button[3]) // 2)
print("model picks", centre, "→ click", to_screen(*centre))
print("forgetting to scale clicks", centre, "which is half way to the corner")
```

```output
model picks (620, 360) → click (1240, 720)
forgetting to scale clicks (620, 360) which is half way to the corner
```

```bench
id: gui-grounding-click
title: Hit the target
fallback: Change the target size and aiming error and see the hit rate.
```

## Reading the numbers

The model saw an image at half the screen's size, so each coordinate must be doubled. Forget it and the click lands at a quarter of the screen's area from the true target, on something else entirely. Similar traps come from display scaling and multiple monitors. Errors like these look like poor reasoning in a trace, so check the coordinate conversion first.

## The loop

Screenshot, decide, act, **screenshot again** to confirm. Small targets, scrolling and unexpected dialogs cause most errors. [OSWorld](https://arxiv.org/abs/2404.07972) measures such tasks on real operating systems; its 2024 paper reported that people completed over 72% of the tasks and the best model then about 12%. Scores have risen since.

Prefer an API or a command line when one exists.

## Practise

<details><summary>Why take a screenshot after every action?</summary>
The click may have missed, or something else may have appeared.
</details>

## Key terms

* **Grounding:** connecting a description to a place on the screen.
