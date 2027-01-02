Is the door opening or closing? One photograph can't tell you. Video has something that pictures lack: **change**. The surprise is how often networks for video manage without using it.

**You need:** [[The Convolution Operation]] and [[Receptive Fields and Depth]].

## The order of things

Here is the smallest possible video task. A dot moves to the left or to the right. Which is it?

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(0)
def clip(direction, frames=6, size=16):
    start = rng.integers(0, size)
    v = np.zeros((frames, size))
    for t in range(frames):
        v[t, (start + direction * t) % size] = 1
    return v + rng.normal(0, 0.1, v.shape)
labels = rng.integers(0, 2, 2000)
clips = np.array([clip(1 if l else -1) for l in labels])

def score(features):
    m = LogisticRegression(max_iter=500).fit(features[:1500], labels[:1500])
    return m.score(features[1500:], labels[1500:])

def moved(v, by):                                         # is there something where it was a moment ago, shifted?
    return (v[:, 1:] * np.roll(v[:, :-1], by, axis=2)).sum((1, 2))
print(f"one frame:               {score(clips[:, 2]):.2f}")
print(f"average of all frames:   {score(clips.mean(1)):.2f}")
print(f"a detector of movement:  {score(np.column_stack([moved(clips, 1), moved(clips, -1)])):.2f}")
```

```output
one frame:               0.48
average of all frames:   0.48
a detector of movement:  1.00
```

One frame is a coin toss. Averaging over the frames doesn't help either: the same spots are lit, whichever way it went. Only something that looks at **two moments together** can solve it.

## Filters with a third dimension

The detector above multiplies one frame by the next one, shifted. That's a hand-made filter over space **and** time. So let the network learn such filters: not 3 × 3 pixels, but 3 × 3 × 3, with time as the third side ([3D convolutions, 2014](https://arxiv.org/abs/1412.0767)).

Other ways lead to the same place:

| Idea | How | Price |
| --- | --- | --- |
| each frame alone, then average | a picture network, 16 times | cheap, and blind to order |
| two streams | one sees pictures, one sees the movement of each pixel | the movement must be computed first |
| 3D filters | space and time at once | many weights |
| first space, then time | a 3 × 3 filter, then one along time | cheaper, often just as good |
| attention over space and time | small blocks of video as tokens | strong, and hungry |

## The shortcut

On many collections of short clips, the first row does surprisingly well. Swimming happens in a pool, and football on grass. The **background** gives it away, and the movement is never needed.

So a good score doesn't show that your network understands movement. The check is to play the test clips **in a random order of frames**: if the score doesn't fall, it was looking at the scenery. And if your task is about movement, such as "pretending to open a bottle", choose data in which every action happens in the same kinds of place.

## It's a matter of size

Ten seconds at 30 frames a second are 300 pictures. Neighbouring ones are nearly the same. So systems look at few:

* 8 to 32 frames, spread over the clip. Fast actions fall through the gaps.
* A large part of a video can be **hidden** in training. Networks learn to fill in clips with 90% covered, which also makes training cheap ([VideoMAE, 2022](https://arxiv.org/abs/2203.12602)).
* For an hour-long film, first find the interesting moments, and then look closely.

## Not only "what", but "when"

Labelling a clip is the easy version. Harder, and more useful: **when** does the goal fall in this 90-minute recording? Nearly everything is "nothing happens". This is the problem of rare events again ([[Class Imbalance]]), and people don't even agree on the exact second when an action begins.

## Practise

<details><summary>A network recognises "playing the piano" with 95%. How do you test whether it looks at the hands?</summary>
Show it a piano with nobody playing. If it still says "playing the piano", it has learned to recognise pianos.
</details>

<details><summary>Why is a random split of clips from one long video a mistake?</summary>
Neighbouring clips are almost the same. The network is tested on what it has practically seen. Split by video.
</details>

## Key terms

* **3D convolution:** a filter that covers space and time together.
* **Scene bias:** recognising an action by its surroundings.
* **Temporal localisation:** finding when something happens in a long video.
