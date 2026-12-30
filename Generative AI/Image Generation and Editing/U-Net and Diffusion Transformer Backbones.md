The denoiser takes a noisy latent and outputs a prediction of the same shape. Two architectures dominate: the **U-Net** and the **diffusion Transformer**.

**You need:** [[Text-to-Image Pipelines]].

![A U-Net shrinks the input, then grows it back, with links across that carry detail.](_figures/unet.svg)

## The problem both solve

To remove noise from one corner, the network may need to know what is in the opposite corner, and it must still output fine detail at full resolution.

## U-Net: down, then up

```python
size, channels = 64, 320
down = []
for factor in (1, 2, 4):
    down.append((size // factor, channels * factor))
for level, (s, c) in enumerate(down):
    print(f"down {level}: {s:2}×{s:2}, {c:4} channels")
for level, (s, c) in reversed(list(enumerate(down))):
    print(f"up   {level}: {s:2}×{s:2}, joined with down {level} by a skip connection")
```

```output
down 0: 64×64,  320 channels
down 1: 32×32,  640 channels
down 2: 16×16, 1280 channels
up   2: 16×16, joined with down 2 by a skip connection
up   1: 32×32, joined with down 1 by a skip connection
up   0: 64×64, joined with down 0 by a skip connection
```

Low resolutions see the whole composition; **skip connections** return the fine detail lost on the way down. The design comes from medical image segmentation ([Ronneberger and others, 2015](https://arxiv.org/abs/1505.04597)).

## Diffusion Transformer: patches as tokens

```python
height, width, channels, patch = 32, 32, 4, 2
tokens = (height // patch) * (width // patch)
print(f"latent {height}×{width}×{channels} → {tokens} tokens of {patch * patch * channels} numbers each")
```

```output
latent 32×32×4 → 256 tokens of 16 numbers each
```

A plain Transformer processes them, with the time step and condition injected through the normalisation layers. Quality improved steadily with more computation ([Peebles and Xie, 2022](https://arxiv.org/abs/2212.09748)), and many recent image and video generators use this family.

## The difference in one line

A U-Net gets global context by **shrinking** the image, so that far-apart places become neighbours. A Transformer gets it by letting every patch **attend** to every other, at a cost that grows with the square of the number of patches. Halving the patch size gives four times the tokens and sixteen times the attention pairs.

## Telling the network the time

The same network handles every noise level, so it must be told which one, usually through sinusoidal features like [[Positional Encoding]].

## Practise

<details><summary>Why must the output have the same shape as the input?</summary>
It predicts noise (or velocity) for every element of the latent.
</details>

## Key terms

* **Backbone:** the main network inside a system.
