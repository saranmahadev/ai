A plain autoencoder's codes are scattered anywhere, so a random code decodes to rubbish. A **variational autoencoder (VAE)** makes the encoder output a small cloud rather than a point, and pulls all clouds towards one standard normal distribution. Then new data comes from decoding random codes.

**You need:** [[Autoencoders]] and [[Generative vs Discriminative Models]].

![An encoder gives a mean and spread, a code is sampled from them, and a decoder turns it into data.](_figures/vae.svg)

## Why clouds instead of points

If every image is encoded as a single point, the decoder only learns what to do at those points. Making each code a small cloud forces the decoder to give sensible output for everything nearby, and pulling the clouds together leaves fewer empty gaps between them.

## The objective

We want to maximise the probability of the data, p(x) = ∫p(x|z)p(z)dz, which cannot be computed. A lower bound can (the **ELBO**):

$$\ln p(x) \ge E_{q(z|x)}[\ln p(x|z)] - \mathrm{KL}\big(q(z|x)\,\|\,p(z)\big)$$

The first term asks for good reconstruction. The second keeps the codes close to the standard normal we will sample from.

## Sampling without blocking gradients

Write z = μ + σε with ε standard normal. The randomness is now an input, so gradients flow to μ and σ (the **reparameterisation trick**).

## One point, followed

The encoder does not output a code. It outputs a centre μ and a spread σ (as ln σ², so that any number is valid). A code is then drawn from that cloud.

```python
import numpy as np

x = np.array([2.0, 0.0])                       # a data point
mu, logv = np.array([1.2, -0.3]), np.array([-2.0, -1.0])    # what an encoder might output
sigma = np.exp(logv / 2)
eps = np.array([0.5, -1.0])                    # fresh noise
z = mu + sigma * eps
print("spread  ", np.round(sigma, 2))
print("sample z", np.round(z, 2))
kl = 0.5 * (mu ** 2 + sigma ** 2 - 1 - logv)
print("KL cost per code number", np.round(kl, 2), " total", round(float(kl.sum()), 2))
```

```output
spread   [0.37 0.61]
sample z [ 1.38 -0.91]
KL cost per code number [1.29 0.23]  total 1.52
```

The decoder would now turn z back into a point, and the reconstruction term would measure how far it lands from (2, 0). The KL term charges for two things: a centre far from zero (μ²) and a spread different from 1. For two normal distributions it has this exact form, so no sampling is needed to compute it:

$$\mathrm{KL} = \tfrac12 \sum_j \big(\mu_j^2 + \sigma_j^2 - 1 - \ln \sigma_j^2\big)$$

The first code number pays more, mainly because its centre sits at 1.2.

## Train it

Every lesson in this chapter learns the same target, eight small blobs in a ring, so the methods can be compared. The shared code:

```python
import numpy as np
rng = np.random.default_rng(0)
centres = 2 * np.array([[np.cos(a), np.sin(a)] for a in np.arange(8) * np.pi / 4])

def ring(n):
    return centres[rng.integers(0, 8, n)] + rng.normal(0, 0.1, (n, 2))

def report(x):
    d = np.linalg.norm(x[:, None] - centres[None], axis=2)
    good = d.min(1) < 0.3
    modes = sum((d.argmin(1)[good] == k).sum() > len(x) * 0.02 for k in range(8))
    return f"samples on a blob {good.mean():.0%}, blobs covered {modes}/8"

class MLP:
    """A small ReLU network with hand-written gradients and Adam."""

    def __init__(self, *sizes):
        self.p = [x for a, b in zip(sizes, sizes[1:]) for x in (rng.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b))]
        self.m, self.v, self.t = [0 * x for x in self.p], [0 * x for x in self.p], 0

    def __call__(self, x):
        self.h, n = [x], len(self.p) // 2
        for i in range(n):
            z = self.h[-1] @ self.p[2 * i] + self.p[2 * i + 1]
            self.h.append(np.maximum(z, 0) if i < n - 1 else z)
        return self.h[-1]

    def back(self, d):
        """Return (gradients of the weights, gradient of the input) for output gradient d."""
        g = [None] * len(self.p)
        for i in range(len(self.p) // 2 - 1, -1, -1):
            g[2 * i], g[2 * i + 1] = self.h[i].T @ d, d.sum(0)
            d = d @ self.p[2 * i].T
            if i:
                d = d * (self.h[i] > 0)
        return g, d

    def adam(self, g, lr=1e-3, b1=0.9):
        self.t += 1
        for k, (p, gr) in enumerate(zip(self.p, g)):
            self.m[k] = b1 * self.m[k] + (1 - b1) * gr
            self.v[k] = 0.999 * self.v[k] + 0.001 * gr * gr
            p -= lr * (self.m[k] / (1 - b1 ** self.t)) / (np.sqrt(self.v[k] / (1 - 0.999 ** self.t)) + 1e-8)
```

```python
def vae(beta=1.0, steps=4000, s=0.1):
    enc, dec = MLP(2,64,64,4), MLP(2,64,64,2)
    for _ in range(steps):
        x=ring(128); h=enc(x); mu,logv=h[:,:2],h[:,2:]
        eps=rng.normal(size=mu.shape); z=mu+np.exp(logv/2)*eps
        out=dec(z); dr=(out-x)/s**2/len(x)
        g,dz=dec.back(dr)
        dmu=dz+beta*mu/len(x); dlv=dz*eps*np.exp(logv/2)/2+beta*(np.exp(logv)-1)/2/len(x)
        ge,_=enc.back(np.c_[dmu,dlv]); enc.adam(ge,2e-3); dec.adam(g,2e-3)
    x=ring(2000); h=enc(x); mu,logv=h[:,:2],h[:,2:]
    kl=np.mean(np.sum(mu**2+np.exp(logv)-1-logv,1))/2
    rec=np.mean(np.sum((dec(mu)-x)**2,1))
    print("beta",beta,"recon",round(float(rec),3),"KL",round(float(kl),2),"|",report(dec(rng.normal(size=(2000,2)))))
for b in (0.01, 1.0, 20.0):
    vae(b)
```

```output
beta 0.01 recon 0.001 KL 10.69 | samples on a blob 7%, blobs covered 1/8
beta 1.0 recon 0.015 KL 3.69 | samples on a blob 56%, blobs covered 8/8
beta 20.0 recon 0.023 KL 2.26 | samples on a blob 59%, blobs covered 8/8
```

The KL weight β is a trade-off:

* **small β:** near-perfect reconstruction, but codes do not fill the normal distribution, so random codes mostly land between blobs,
* **larger β:** smoother code space and more blobs, at the price of blurrier output.

```bench
id: vae-sample
title: Sample from the code space
fallback: Move the mean and spread of a code and watch what is decoded.
```

## Reading the three settings

At β = 0.01 reconstruction is nearly perfect (0.001) and random codes hit only one blob: the codes sit far from where we later sample. At 1.0 all 8 blobs appear and 56% of samples lie on one. At 20 little changes but reconstruction is worse. Good reconstruction and good generation are different goals.

## Push β until it breaks

```python
vae(200.0)
```

```output
beta 200.0 recon 3.934 KL 0.02 | samples on a blob 0%, blobs covered 0/8
```

Now the KL is close to zero: every input is encoded as almost the same cloud, the standard normal itself. The code carries no information about the input, so the best the decoder can do is produce an average, which for a ring of blobs is the empty middle. This is **posterior collapse**. The warning sign is a KL near zero together with a poor reconstruction. A very strong decoder, one that can model the data without any code, can collapse even at β = 1. A common remedy is to raise β gradually from zero during training.

## Character

Stable to train, gives a probability bound and a usable code, but samples tend to be blurry on images. Today VAEs often serve as the compressor inside [[Latent Diffusion]].

Source: Kingma and Welling, [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114) (2013).

## Practise

<details><summary>What happens if β is huge?</summary>
The encoder ignores the input and every code looks like the prior: "posterior collapse".
</details>

## Key terms

* **ELBO:** a computable lower bound on the log-probability of the data.
