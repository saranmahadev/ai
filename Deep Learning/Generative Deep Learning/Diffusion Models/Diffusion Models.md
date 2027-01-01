A **diffusion model** generates by cleaning up. It is trained to remove a little noise from a noisy picture, and then, starting from nothing but noise, it does so again and again until a picture appears.

**You need:** [[Normalizing Flows]] and [[Variational Autoencoders]].

![A clean point is turned step by step into pure noise by a fixed rule. Going back, a trained network removes a little noise at each step.](_figures/diffusion-chain.svg)

## Running the film backwards

Drop ink into water and it spreads until nothing of the drop's shape remains. Spreading is easy; un-spreading looks impossible. But watch a very short piece of the film, a hundredth of a second, and each bit of ink has hardly moved. Guessing where it just came from is a small problem, not a hopeless one.

That is the whole trick: a jump from noise to picture is too hard to learn, so cut it into many steps, each easy enough.

## Why it was worth inventing

The generators before it each paid a price.

| Model | Price |
| --- | --- |
| [[Variational Autoencoders]] | squeezing data through a small cloudy code tends to blur it |
| [[Generative Adversarial Networks]] | two networks in a contest, which can collapse or refuse to settle |
| [[Normalizing Flows]] | every layer must be invertible, which limits the network |

Diffusion training is ordinary regression: show a noisy example, ask for the noise, measure the error. Any network will do, and there is no opponent. Its own price comes later: generating takes many passes through the network instead of one.

## One idea at a time

1. [[Adding Noise Step by Step]]: the forward half, which needs no learning, and the shortcut that reaches any noise level in one line.
2. [[Learning to Remove Noise]]: what the network is asked for, and why its answer points towards the data.
3. [[Noise Schedules]]: how much noise to add at each step, and what goes wrong when the last step is not quite noise.

Then [[Diffusion Sampling]] uses the trained network to generate, and [[Latent Diffusion]] makes it affordable for large images.

The idea is from Sohl-Dickstein and others ([2015](https://arxiv.org/abs/1503.03585)). Ho, Jain and Abbeel's [DDPM](https://arxiv.org/abs/2006.11239) (2020) made it work well on images.

## Practise

<details><summary>Why are many small steps easier to learn than one large one?</summary>
A slightly noisy picture nearly determines the cleaner one it came from, so there is little to guess. Pure noise could have come from any picture at all.
</details>

## Key terms

* **Forward process:** the fixed rule that turns data into noise.
* **Reverse process:** the learned steps that turn noise back into data.
