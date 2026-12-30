**Interpolation** makes new frames between existing ones. **Editing** changes a video without breaking its continuity.

**You need:** [[Inpainting and Outpainting]] and [[Video Generation and Temporal Consistency]].

## The question to answer

For a new frame between two others, "what value was halfway here?" is the wrong question. "Where was each thing halfway through its movement?" is the right one.

## Blending is not motion

```python
import numpy as np
a, b = np.zeros(16), np.zeros(16)
a[2], b[8] = 1, 1                              # a dot moves from 2 to 8

blend = (a + b) / 2
moved = np.roll(a, 3)                          # half of the motion of 6 pixels
print("blend: ", blend.astype(float).tolist())
print("motion:", moved.tolist())
```

```output
blend:  [0.0, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
motion: [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
```

Averaging shows two faint dots. A correct middle frame needs to know **where things moved**: the **optical flow**.

```bench
id: frame-interpolation
title: The frame in between
fallback: Compare a cross-fade with motion-based interpolation.
```

## Finding the motion

```python
errors = {shift: np.abs(np.roll(a, shift) - b).sum() for shift in range(-6, 7)}
print("best shift:", min(errors, key=errors.get))
```

```output
best shift: 6
```

Real frames have many motions, occlusions and objects that were not visible before; learned interpolators and generative models fill those in.

## Reading the three rows

The blend shows the dot twice at half strength, at both positions. Finding that the best shift is 6 and moving the dot half that distance gives one full dot in between. The search works here because one rigid thing moved. When something becomes visible that was hidden in both frames, there is no motion to follow, and it must be invented.

## Editing

Editing frame by frame flickers. Methods share attention or features across frames, or edit one frame and **propagate** along the motion.

## Practise

<details><summary>What appears when a moving object uncovers background?</summary>
A region that exists in neither neighbour fully; it has to be taken from another frame or invented.
</details>

## Key terms

* **Optical flow:** the motion of each pixel between frames.
