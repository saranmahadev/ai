**Pose estimation** finds the joints of a body, such as shoulders, elbows and knees, and connects them into a stick figure. It answers what a person is **doing**, which a box around them cannot.

**You need:** [[Object Detection and Segmentation]] and [[Labelling Every Pixel]].

## Do not ask for two numbers

The obvious design is to have the network output an x and a y for each joint. It tends to work less well. Turning a whole picture into one exact number is an awkward task, and when the left wrist might be in either of two places, the best single guess is half way between them, where there is no wrist.

The usual answer is a **heatmap**. For each joint the network draws a picture: bright where that joint probably is, dark elsewhere. The training target is a soft blob on the true position.

```python
import numpy as np

def blob(x, y, size=48, spread=2.0):
    ys, xs = np.mgrid[:size, :size]
    return np.exp(-((xs - x) ** 2 + (ys - y) ** 2) / (2 * spread ** 2))

def peak(h):
    y, x = np.unravel_index(h.argmax(), h.shape)
    return int(x), int(y)

unsure = 0.6 * blob(10, 20) + 0.4 * blob(38, 22)        # the wrist is at one of two places
ys, xs = np.mgrid[:48, :48]
mean = (float((unsure * xs).sum() / unsure.sum()), float((unsure * ys).sum() / unsure.sum()))
print("average of the two guesses:", tuple(round(v, 1) for v in mean), "← nobody's wrist")
print("brightest point:           ", peak(unsure), f" confidence {unsure.max():.1f}")
```

```output
average of the two guesses: (21.2, 20.8) ← nobody's wrist
brightest point:            (10, 20)  confidence 0.6
```

A heatmap can say "here, or possibly there". The brightest point picks one, and its brightness says how sure the network is. A joint hidden behind a table gives a dim map, and you can choose to ignore it.

## The cost of a coarse map

Heatmaps are usually made smaller than the picture to save memory, and then a peak falls on whole cells only:

```python
def refine(h):
    x, y = peak(h)
    near = h[y - 2:y + 3, x - 2:x + 3]
    oy, ox = np.mgrid[-2:3, -2:3]
    return x + (near * ox).sum() / near.sum(), y + (near * oy).sum() / near.sum()

true = (81.0, 126.0)                                    # position in the full picture
h = blob(true[0] / 4, true[1] / 4)                      # a map at a quarter of the size
for name, (x, y) in (("brightest cell", peak(h)), ("weighted around it", refine(h))):
    print(f"{name:19} → ({4 * x:.1f}, {4 * y:.1f}), off by {np.hypot(4 * x - true[0], 4 * y - true[1]):.1f} px")
```

```output
brightest cell      → (80.0, 124.0), off by 2.2 px
weighted around it  → (80.4, 124.8), off by 1.3 px
```

Looking at the brightness of the neighbours recovers a position **between** cells. It costs nothing and is worth doing always.

## Whose elbow is it?

With several people in view, the maps show eight elbows and no owners.

* **Top-down:** detect each person first, then find one pose inside each box. Accurate, and the time grows with the number of people. If the detector misses someone, so does the pose.
* **Bottom-up:** find all joints at once, then sort them into people. The time hardly depends on the crowd. [OpenPose](https://arxiv.org/abs/1611.08050) (2016) also predicted, along each limb, the **direction** from one joint to the next, so that each elbow could be joined to the right shoulder.

## From flat to solid

A picture is flat, and the same flat stick figure can come from different real poses: is that arm reaching towards you or away? To recover depth, models use what they have learned about how bodies bend, a second camera, or the frames before and after.

## Where it is used, and where it fails

Coaching, physiotherapy, animation, sign-language research, and driver assistance that wonders if a pedestrian is about to step out.

Failures gather at unusual poses, loose clothing, people partly hidden, and left–right confusion when someone faces away. Training sets hold mostly able-bodied adults standing or walking; test on children, wheelchair users and people lying down if they will use your product. Treat a pose as personal data too: how someone walks can identify them.

## Practise

<details><summary>Why is a heatmap better than two numbers when a joint is hidden?</summary>
It can spread out or stay dim, showing uncertainty. Two numbers always look equally sure.
</details>

<details><summary>You need poses for 200 dancers in one frame, live. Top-down or bottom-up?</summary>
Bottom-up. Top-down would run the pose network 200 times per frame.
</details>

## Key terms

* **Keypoint:** a named point to be located, such as a joint.
* **Heatmap:** a map of how likely a keypoint is at each position.
