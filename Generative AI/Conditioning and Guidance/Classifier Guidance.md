A [[Diffusion Models|diffusion model]] generates anything from its training data. **Classifier guidance** steers it: at each denoising step, also move in the direction that makes a classifier more sure of the class you want.

**You need:** [[Diffusion Models]].

## The intuition

Picture the data as hills of probability. The score points uphill, so repeatedly stepping along it from noise leads to plausible images. A classifier adds a second slope, uphill towards "looks like a cat". Following the sum finds images that are both.

## The score view

A diffusion model learns, for noisy data x, the **score** ∇ₓ log p(x): the direction towards more probable data. We want samples given a class y. By Bayes' theorem,

$$\nabla_x \log p(x \mid y) = \nabla_x \log p(x) + \nabla_x \log p(y \mid x)$$

since p(y) does not depend on x. So: the model's score **plus** a classifier's gradient. Scaling the second term by s > 1 pushes harder:

$$\tilde{s}(x) = \nabla_x \log p(x) + s\,\nabla_x \log p(y \mid x)$$

## Check it on a case with an exact answer

For a mixture of Gaussians the score and the classifier can be written down, so the identity can be tested:

```python
import numpy as np

# Two classes of 2D data, each a mixture of round Gaussians: (centre, class)
MODES = np.array([[2.0, 1.5], [2.0, -1.5], [-1.0, 0.0]])
CLASS = np.array([0, 0, 1])
SPREAD = 0.5

def score(x, sigma, cls=None):
    """Exact gradient of log density of the data after adding noise of size sigma."""
    keep = np.ones(3, bool) if cls is None else CLASS == cls
    var = SPREAD ** 2 + sigma ** 2
    d = MODES[keep][None] - x[:, None]                        # (samples, modes, 2)
    logp = -(d ** 2).sum(2) / (2 * var)
    r = np.exp(logp - logp.max(1, keepdims=True))
    r /= r.sum(1, keepdims=True)
    return (r[..., None] * d).sum(1) / var

def log_p_class(x, sigma, cls):
    var = SPREAD ** 2 + sigma ** 2
    w = np.exp(-((MODES[None] - x[:, None]) ** 2).sum(2) / (2 * var))
    return np.log(w[:, CLASS == cls].sum(1) / w.sum(1))

x, sigma, h = np.array([[0.3, 0.4]]), 1.0, 1e-5
classifier_grad = [(log_p_class(x + h * e, sigma, 0) - log_p_class(x - h * e, sigma, 0))[0] / (2 * h) for e in np.eye(2)]
print("score + classifier gradient:", np.round(score(x, sigma)[0] + classifier_grad, 5))
print("conditional score:          ", np.round(score(x, sigma, 0)[0], 5))
```

```output
score + classifier gradient: [1.36    0.21549]
conditional score:           [1.36    0.21549]
```

```bench
id: classifier-guidance
title: Push towards a class
fallback: Change the guidance scale and watch a sample's path bend towards the chosen class.
```

## Reading the two lines

The two vectors agree, which is Bayes' theorem holding numerically: model score plus classifier gradient equals the class-conditional score. With scale 1 nothing is approximated here. Scales above 1 no longer correspond to the true conditional distribution; they sample a sharpened version that favours what the classifier is most sure of.

## The catch

The classifier must work on **noisy** images at every noise level, so it has to be trained separately and specially. [Classifier-free guidance](https://arxiv.org/abs/2207.12598) removes that need. Source: [Dhariwal and Nichol, 2021](https://arxiv.org/abs/2105.05233).

## Practise

<details><summary>Why can an ordinary image classifier not be used directly?</summary>
It was trained on clean images and behaves unpredictably on noisy ones.
</details>

## Key terms

* **Score:** the gradient of the log probability density.
