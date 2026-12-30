A video is many images that must **agree with each other**. Generating each frame separately gives flicker.

**You need:** [[Text-to-Image Pipelines]].

## Why frames must know each other

A model making one plausible frame at a time can choose a different shirt pattern each time. Each frame is fine; the sequence is not.

## Flicker, measured

Each frame = the same scene plus generation noise. Compare independent noise with noise that is partly shared:

```python
import numpy as np
rng = np.random.default_rng(0)
scene, frames = rng.random((16, 16)), 24

def video(shared):
    base = rng.normal(size=scene.shape)
    return np.array([scene + 0.2 * (np.sqrt(shared) * base + np.sqrt(1 - shared) * rng.normal(size=scene.shape))
                     for _ in range(frames)])

for shared in (0.0, 0.5, 0.95):
    v = video(shared)
    print(f"shared noise {shared:4}: change between frames {np.abs(np.diff(v, axis=0)).mean():.3f}")
```

```output
shared noise  0.0: change between frames 0.227
shared noise  0.5: change between frames 0.157
shared noise 0.95: change between frames 0.050
```

Real models do not just share noise: they **attend across frames**, so each frame is generated knowing the others.

## Tokens in space and time

Cut the video into small space–time blocks and use a diffusion Transformer:

```python
frames, height, width = 120, 90, 160            # a short latent video
pt, p = 2, 2
tokens = (frames // pt) * (height // p) * (width // p)
print(f"{tokens:,} tokens; full attention pairs: {tokens ** 2:.1e}")
```

```output
216,000 tokens; full attention pairs: 4.7e+10
```

That cost is why video models compress hard, factor attention into space and time, and produce short clips ([Video Diffusion Models, 2022](https://arxiv.org/abs/2204.03458)).

## Reading the figures

Sharing noise reduces the change between frames from 0.227 to 0.050. Too much sharing would freeze the picture, so this is only part of the answer. The token count explains the rest: 216,000 tokens give 47 billion attention pairs. Attending within each frame and along time separately costs far less, but relates distant places at different times only indirectly.

## Remaining failures

Objects that appear, vanish or change identity, and physics that looks almost right. A plausible video is not a simulation of the world.

## Practise

<details><summary>Why are long videos harder than many short ones?</summary>
Consistency must hold across far more frames than the model attends to at once.
</details>

## Key terms

* **Temporal consistency:** things staying themselves from frame to frame.
