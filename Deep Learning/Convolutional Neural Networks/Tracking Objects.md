A detector finds six people in every frame of a film. But it has no memory. In the next frame it finds six people again, and doesn't know that they are the same ones. To count visitors, or to see where a ball is going, you need to link the boxes over time. That is **tracking**.

**You need:** [[Object Detection and Segmentation]] and [[Kalman Filters]].

## Link each box to its past

The usual recipe is "detect, then link":

1. Run the detector on each frame.
2. For each track so far, **predict** where its box should be now.
3. Match predictions and new boxes, with as much overlap as possible.
4. Boxes left over start new tracks. Tracks without a box wait a little, and then end.

Why predict first? Because people move, and cross each other's path.

```python
import numpy as np
from itertools import permutations
def iou(a, b, w=10):                                       # boxes 10 wide, given by their left edge
    both = max(0, w - abs(a - b)); return both / (2 * w - both)

# two people walking towards each other and past each other
A, B = [0 + 6 * t for t in range(11)], [60 - 6 * t for t in range(11)]
rng = np.random.default_rng(0)
frames = [[float(a), float(b)] if rng.random() < 0.5 else [float(b), float(a)] for a, b in zip(A, B)]      # the order says nothing

def track(use_motion):
    pos, speed = list(frames[0]), [0.0, 0.0]
    if pos[0] > pos[1]: pos = pos[::-1]                    # track 0 starts on the left
    path = [[pos[0]], [pos[1]]]
    for boxes in frames[1:]:
        guess = [p + v if use_motion else p for p, v in zip(pos, speed)]
        best = max(permutations(boxes), key=lambda o: sum(iou(g, b) - 0.001 * abs(g - b) for g, b in zip(guess, o)))
        speed = [b - p for p, b in zip(pos, best)]; pos = list(best)
        for k in (0, 1): path[k].append(best[k])
    return path[0]

for name, m in (("nearest box", False), ("with prediction", True)):
    print(f"{name:16} person 1: {[int(v) for v in track(m)]}")
```

```output
nearest box      person 1: [0, 6, 12, 18, 24, 30, 24, 18, 12, 6, 0]
with prediction  person 1: [0, 6, 12, 18, 24, 30, 36, 42, 48, 54, 60]
```

The first tracker swaps the two at the moment they pass, and person 1 turns round and walks back. No one did that. The second knows which way each was going, and follows through. A [[Kalman Filters|Kalman filter]] does this properly, and also says how unsure the guess is.

## When motion isn't enough

Somebody walks behind a pillar, and comes out three seconds later. The predicted place is long out of date. Now **appearance** helps: a small network turns each box into a vector, trained so that pictures of one person lie close together ([DeepSORT, 2017](https://arxiv.org/abs/1703.07402)). Compare the vector with those of the lost tracks.

Each has its weakness. Motion fails after long gaps, and appearance fails with a football team in the same shirts. So trackers use both.

## Don't throw away the doubtful ones

Detectors give a score, and it's tempting to keep only boxes above 0.5. But a person half hidden gets 0.3. Dropping the box breaks the track. **ByteTrack** ([2021](https://arxiv.org/abs/2110.06864)) links the sure boxes first, and then offers the **doubtful** ones to the tracks still without a partner. A doubtful box where a person is expected is probably that person. This small idea helped more than many large ones.

## How is it scored?

Count misses, false boxes and **swaps** of identity. One number that mixes them hides what matters to you. For counting visitors, swaps hardly matter, since the number stays right. For following one suspect through a station, a single swap ruins everything. So look at how long each track stays true.

## Where it fails

* **Crowds,** with everyone hidden by someone.
* **Few frames a second.** If a car moves further than its own length between two frames, no boxes overlap.
* **A moving camera.** Everything shifts at once. Work out the camera's motion first, and take it off.
* **Cuts in a film.** All tracks must end there.

And ask whether you should. Following people through a city is among the most sensitive uses of AI, and is restricted in many countries. For counting, you need no identities at all.

## Practise

<details><summary>A tracker reports 300 visitors, and there were 200. What is the likely cause?</summary>
Broken tracks. Each time somebody is hidden and comes back, they get a new number.
</details>

<details><summary>Why not simply wait longer before ending a lost track?</summary>
Then a new person who appears at the predicted place takes over the old identity.
</details>

## Key terms

* **Data association:** deciding which new box belongs to which track.
* **Identity swap:** two tracks exchanging their objects.
* **Re-identification:** recognising someone again by their looks after a gap.
