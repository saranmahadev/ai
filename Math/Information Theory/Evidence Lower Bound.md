Many models explain data x with hidden variables z. Their likelihood needs a sum over every z, which is usually impossible. The **ELBO** is a computable quantity that is never larger, so we raise it instead.

**You need:** [[KL Divergence]], [[Maximum Likelihood]] and [[Sampling and Monte Carlo]].

## The identity

Pick any distribution q(z) over the hidden variable. Using p(x) = p(x, z) / p(z | x) and averaging over q:

$$\log p(x) = \underbrace{E_q[\log p(x,z) - \log q(z)]}_{\text{ELBO}} + D\big(q(z)\,\|\,p(z\mid x)\big)$$

The KL term is never negative, so **ELBO ≤ log p(x)**, with equality when q is the true posterior.

![A bar for log p(x) split into the ELBO and the gap, which is the divergence from q to the posterior.](_figures/elbo.svg)

Raising the ELBO over q tightens the bound; raising it over the model's parameters improves the model.

## Check it exactly

Two hidden causes, one observation.

```python
import numpy as np
prior = np.array([0.7, 0.3])                 # p(z)
likelihood = np.array([0.1, 0.8])            # p(x | z) for the observed x
joint = prior * likelihood
evidence = joint.sum()
posterior = joint / evidence

def elbo(q): return float(np.sum(q * (np.log(joint) - np.log(q))))
def kl(a, b): return float(np.sum(a * np.log(a / b)))

print("log p(x)", round(float(np.log(evidence)), 4), " posterior", np.round(posterior, 4))
for q in (np.array([0.5, 0.5]), np.array([0.9, 0.1]), posterior):
    print(np.round(q, 3), round(elbo(q), 4), "+", round(kl(q, posterior), 4), "=", round(elbo(q) + kl(q, posterior), 4))
```

```output
log p(x) -1.1712  posterior [0.2258 0.7742]
[0.5 0.5] -1.35 + 0.1789 = -1.1712
[0.9 0.1] -2.211 + 1.0398 = -1.1712
[0.226 0.774] -1.1712 + 0.0 = -1.1712
```

## Reading the three rows

For each choice of q the ELBO plus the gap gives the same −1.1712. Moving q cannot change log p(x), only how much of it the bound captures. When q equals the posterior, the gap is zero.

## The form used in practice

$$\text{ELBO} = \underbrace{E_q[\log p(x\mid z)]}_{\text{reconstruction}} - \underbrace{D\big(q(z)\,\|\,p(z)\big)}_{\text{stay near the prior}}$$

Take z ~ N(0, 1) and x | z ~ N(z, 1). Then p(x) is N(0, 2) and the posterior is N(x/2, 1/2), so we can check.

```python
x = 2.0
def elbo_gauss(m, v):
    reconstruction = -0.5 * np.log(2 * np.pi) - 0.5 * ((x - m) ** 2 + v)
    divergence = 0.5 * (m ** 2 + v - 1 - np.log(v))
    return float(reconstruction - divergence)

print("log p(x)", round(float(-0.5 * np.log(4 * np.pi) - x ** 2 / 4), 4))
for m, v in ((0, 1), (2, 1), (1, 0.5)):
    print(f"q = N({m}, {v})  ELBO {elbo_gauss(m, v):.4f}")
```

```output
log p(x) -2.2655
q = N(0, 1)  ELBO -3.4189
q = N(2, 1)  ELBO -3.4189
q = N(1, 0.5)  ELBO -2.2655
```

## The reparameterisation trick

To differentiate through a random z, write z = m + √v · ε with ε standard normal. The randomness is then an input, and gradients flow to m and v.

```python
rng = np.random.default_rng(0)
eps = rng.normal(size=200_000)
m, v = 0.0, 1.0
z = m + np.sqrt(v) * eps
print(round(float(np.mean(x - z)), 2), "exact", x - 2 * m)
```

```output
2.0 exact 2.0
```

That is the gradient of the ELBO with respect to m, estimated from samples.

## Where it leads

A **variational autoencoder** lets one network output m and v for each input and another reconstruct x (Kingma and Welling, [2013](https://arxiv.org/abs/1312.6114)). Diffusion models are trained on a bound of the same kind. See [[Deep Learning]].

## Practise

<details><summary>What happens if the divergence term is dropped?</summary>
The encoder shrinks its variance to nothing and places codes anywhere: an ordinary autoencoder, which cannot generate well.
</details>

## Key terms

* **Evidence:** p(x), the probability of the data.
* **ELBO:** a lower bound on its logarithm.
* **Latent variable:** a hidden variable explaining the data.
