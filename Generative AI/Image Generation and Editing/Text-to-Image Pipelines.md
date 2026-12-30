"A red fox in snow" becomes pixels through a chain of models, each with a clear job.

**You need:** [[Classifier-Free Guidance]] and [[Cross-Attention Conditioning for Generation]].

![A prompt is encoded to vectors; a denoiser works on a small latent guided by them; a decoder turns the latent into an image.](_figures/t2i.svg)

## Follow the shapes

The numbers below are those of Stable Diffusion 1.x:

```python
prompt_tokens, text_width = 77, 768
image, latent = (512, 512, 3), (64, 64, 4)

size = lambda s: s[0] * s[1] * s[2]
print(f"text encoder : prompt → {prompt_tokens} × {text_width} vectors")
print(f"start        : random noise of shape {latent}")
print(f"denoiser     : {size(latent):,} numbers instead of {size(image):,} ({size(image) // size(latent)}× fewer)")
steps = 30
print(f"with guidance and {steps} steps: {2 * steps} denoiser calls")
print(f"decoder      : latent → image {image}")
```

```output
text encoder : prompt → 77 × 768 vectors
start        : random noise of shape (64, 64, 4)
denoiser     : 16,384 numbers instead of 786,432 (48× fewer)
with guidance and 30 steps: 60 denoiser calls
decoder      : latent → image (512, 512, 3)
```

## Why work in a latent

Most pixels are redundant: neighbouring ones are alike. A VAE squeezes the image into a much smaller grid that keeps what matters, the expensive denoising happens there, and the decoder restores the detail once at the end.

## The stages

1. A frozen **text encoder** turns the prompt into vectors.
2. A **denoiser** starts from noise and removes it step by step, attending to the text ([[Latent Diffusion]], [[Diffusion Sampling]]).
3. A **decoder** (from a [[Variational Autoencoders|VAE]]) turns the final latent into pixels.
4. Optionally an **upscaler** and a safety filter.

Some systems use a [[Flow Matching]] objective instead of classic diffusion, and others predict image tokens one by one.

## Reading the shapes

The denoiser handles 16,384 numbers instead of 786,432, 48 times fewer, on every one of its steps. With guidance each step needs two calls, so 30 steps make 60. That is why generation time is dominated by the denoiser, and why fewer-step samplers matter more than a faster decoder.

## What can go wrong

Text inside images, hands, counting and spatial relations ("left of") are common weak points. The **seed** fixes the starting noise, so the same seed and settings reproduce an image on the same software and hardware, closely if not always exactly.

## Practise

<details><summary>Why work on a latent instead of pixels?</summary>
It is far smaller, so each step is much cheaper, while the decoder restores fine detail.
</details>

## Key terms

* **Latent:** a compact representation the denoiser works on.
