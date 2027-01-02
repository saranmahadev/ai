Two people talk at once in a room with two microphones. Each microphone picks up both voices, in a different mixture. Can you get the two voices back, without knowing anything about the room? It sounds impossible. It needs just one assumption.

**You need:** [[Principal Component Analysis]] and [[Central Limit Theorem]].

## Mixtures look more normal

The assumption: the two voices have nothing to do with each other. They are **independent**.

And here is the trick. Add up independent things, and the sum looks **more** like a bell curve than each of them alone. That is the [[Central Limit Theorem]] at work. So turn it round. If mixing makes things more normal, then look for the combination of the microphones that is as **un-normal** as possible. That one is not mixed. It is a single voice.

This is **independent component analysis**, ICA.

```python
import numpy as np
from sklearn.decomposition import FastICA, PCA
t = np.linspace(0, 8, 4000)
voice = np.column_stack([np.sign(np.sin(3 * t)), (t * 1.7) % 1 - 0.5])     # a square wave and a saw
voice = (voice - voice.mean(0)) / voice.std(0)
microphones = voice @ np.array([[1.0, 0.6], [0.5, 1.0]]).T

def peaked(x):                                                # 0 for a bell curve
    x = (x - x.mean()) / x.std()
    return (x ** 4).mean() - 3
print("distance from a bell curve:  voices", [round(float(peaked(v)), 2) for v in voice.T],
      "  microphones", [round(float(peaked(m)), 2) for m in microphones.T])

def match(found):
    c = np.abs(np.corrcoef(found.T, voice.T)[:2, 2:])
    return c.max(axis=0).round(2).tolist()
print("PCA matches the voices: ", match(PCA(2).fit_transform(microphones)))
print("ICA matches the voices: ", match(FastICA(2, random_state=0).fit_transform(microphones)))
```

```output
distance from a bell curve:  voices [-1.99, -1.18]   microphones [-1.15, -0.85]
PCA matches the voices:  [0.73, 0.72]
ICA matches the voices:  [1.0, 1.0]
```

The voices are far from a bell curve, and the microphones are nearer to it, just as promised. ICA gets both voices back almost perfectly. [[Principal Component Analysis|PCA]] doesn't.

## Why PCA is not enough

PCA looks for directions of large **spread**, at right angles to each other. That makes its components uncorrelated. But uncorrelated is less than independent, and voices don't arrive at right angles.

| | PCA | ICA |
| --- | --- | --- |
| Looks for | the largest spread | the least normal shape |
| Gives | uncorrelated parts, in order of size | independent parts, in no order |
| Use it to | shorten the data | separate its sources |

In practice PCA comes first, to even out the spreads. Then ICA has only to find the right rotation.

## What it can't tell you

* **How loud.** A quiet voice with a close microphone gives the same recording as a loud one farther away. So the size of each part is lost, and so is its sign.
* **Which is which.** The parts come out in any order.
* **Bell curves.** If two sources are both normal, every rotation of them looks the same. Nothing can be unmixed.

## Where it is used

* **Brain waves.** Electrodes on the head pick up the brain, and every blink of the eye as well. ICA finds the blink as a part of its own. Remove it, and mix the rest again.
* **Heartbeats:** the child's, hidden under the mother's.
* **Finance and sensors:** common causes behind many curves.

For real conversations in an echoing room it's too simple, since the sound arrives several times, with delays. Trained networks do better there.

## Before you believe it

Run it a few times from different starts. Parts that come back every time are likely to be real. Those that change were noise, or you asked for too many.

And ask whether the assumption makes sense. ICA always returns something. If the causes are not independent, the "sources" are an invention.

## Practise

<details><summary>Three people talk, and there are two microphones. Does ICA work?</summary>
Not in this simple form. You need at least as many recordings as sources.
</details>

<details><summary>Why is a mixture closer to a bell curve than its parts?</summary>
It is a sum of independent things, and such sums move towards the normal distribution.
</details>

## Key terms

* **Blind source separation:** recovering sources from mixtures without knowing how they were mixed.
* **Independent component analysis (ICA):** finding combinations that are as far from normal as possible.
