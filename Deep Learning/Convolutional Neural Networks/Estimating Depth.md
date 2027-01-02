Close one eye, and the world stays deep. Yet the picture on the back of your eye is flat. Something in you works out the distance. A robot, a car or a phone that blurs the background has to do the same.

**You need:** [[Object Detection and Segmentation]] and [[Filters, Feature Maps and Channels]].

## Two eyes: it's geometry

Hold up a finger, and look at it with the left and then with the right eye. It jumps against the background. The nearer it is, the further it jumps. That jump is the **disparity** d, and with two cameras a distance B apart, the depth follows at once:

$$Z = \frac{f \cdot B}{d}$$

f is the focal length, measured in pixels. So all you need is to find the same spot in both pictures. Slide a small patch along the same line, and see where it fits best.

```python
import numpy as np
rng = np.random.default_rng(0)
f, B, width = 700, 0.12, 240                             # focal length in pixels, 12 cm between the cameras
depth = np.full(width, 8.0); depth[90:150] = 2.0         # a wall 8 m away, and someone 2 m away in front of it
texture = rng.random(width + 100)

shift = np.round(f * B / depth).astype(int)
right = texture[:width]
left = np.array([right[x - shift[x]] if x >= shift[x] else 0 for x in range(width)]) + rng.normal(0, 0.03, width)

def find(x, half=4, furthest=60):
    patch = left[x - half:x + half + 1]
    costs = [np.abs(patch - right[x - d - half:x - d + half + 1]).sum() if x - d - half >= 0 else np.inf for d in range(1, furthest)]
    return 1 + int(np.argmin(costs))

for x in (75, 120, 200):
    d = find(x)
    print(f"column {x}: jump of {d} pixels → {f * B / d:.1f} m   (true {depth[x]:.0f} m)")
print("an error of 1 pixel means: at 2 m,", round(f * B / 41 - 2.0, 2), "m; at 8 m,", round(f * B / 9.5 - 8, 2), "m")
```

```output
column 75: jump of 10 pixels → 8.4 m   (true 8 m)
column 120: jump of 42 pixels → 2.0 m   (true 2 m)
column 200: jump of 10 pixels → 8.4 m   (true 8 m)
an error of 1 pixel means: at 2 m, 0.05 m; at 8 m, 0.84 m
```

Note the last line. Far away, all jumps are small, and one pixel makes a big difference. Two-camera depth is good near by, and poor in the distance. On a white wall it fails altogether: every patch fits everywhere.

## One eye: it's experience

From a single picture, the geometry has **no** answer. A toy car near by and a real car far off can give exactly the same picture. But you'd guess right anyway. You know how big cars are. You see that one thing hides another, that lines run together, that the far hills are pale.

A network can learn these signs from examples. It takes in a picture, and puts out a depth for each pixel. It is built like a network for segmentation, with a number in place of a class.

What to compare it with? Distances measured with lasers cover few scenes. Films in 3D cover many, but without a scale. The breakthrough was a loss that **ignores** scale and shift, so that all sources could be mixed ([Ranftl and others, 2019](https://arxiv.org/abs/1907.01341)):

```python
def compare(pred, true):
    """Stretch and move the prediction to fit as well as it can, and only then measure."""
    A = np.column_stack([pred, np.ones_like(pred)])
    s, t = np.linalg.lstsq(A, true, rcond=None)[0]
    return np.abs(A @ [s, t] - true).mean()

true = np.array([2.0, 2.1, 4.0, 8.0, 7.9])
print("right shape, wrong scale:", round(compare(true * 0.1 + 3, true), 3))
print("wrong shape:             ", round(compare(true[::-1].copy(), true), 3))
```

```output
right shape, wrong scale: 0.0
wrong shape:              0.625
```

So these networks tell you very well **what is in front of what**. How many metres, they don't say, unless they were trained for one camera or are given a known length. Later ones learned from tens of millions of unlabelled pictures, marked by a teacher network that had been trained on computer-made scenes with perfect depth ([Depth Anything V2, 2024](https://arxiv.org/abs/2406.09414)).

## Which one to use

| | Two cameras | One picture |
| --- | --- | --- |
| Gives | metres | order, and rough shape |
| Fails at | bare walls, glass, far away | unusual scenes, pictures of pictures |
| Good for | robots, measuring | blurred backgrounds, effects, editing |

A poster of a street fools the second kind, which sees a street. Where a mistake can hurt someone, cars carry a laser or radar as well.

## Practise

<details><summary>You move the two cameras twice as far apart. What happens?</summary>
All jumps double, so far things are measured better. But the pictures differ more, and near things may be seen by only one camera.
</details>

<details><summary>A network says that the person is at 0.3 and the wall at 0.9. How many metres is that?</summary>
You can't tell. You only know that the person is nearer.
</details>

## Key terms

* **Disparity:** how far a point moves between two pictures taken side by side.
* **Stereo:** depth from two cameras.
* **Monocular depth:** depth from a single picture, by learned experience.
