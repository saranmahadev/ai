**LayerNorm** centres and scales each vector. **RMSNorm** only scales it, dropping the mean: fewer operations, with similar results.

**You need:** [[Layer Normalization Placement: Pre-Norm vs Post-Norm]].

$$\text{LayerNorm}(x) = g \odot \frac{x - \mu}{\sigma} + b, \qquad \text{RMSNorm}(x) = g \odot \frac{x}{\sqrt{\frac1d \sum x_i^2}}$$

```python
import numpy as np
x = np.array([2.0, 4.0, 6.0, 8.0])
layer = (x - x.mean()) / x.std()
rms = x / np.sqrt((x ** 2).mean())
print("LayerNorm:", np.round(layer, 3), " mean", round(float(layer.mean()), 3))
print("RMSNorm:  ", np.round(rms, 3), " mean", round(float(rms.mean()), 3))
print("RMSNorm ignores overall scale:", np.allclose(x * 10 / np.sqrt(((x * 10) ** 2).mean()), rms))
```

```output
LayerNorm: [-1.342 -0.447  0.447  1.342]  mean 0.0
RMSNorm:   [0.365 0.73  1.095 1.461]  mean 0.913
RMSNorm ignores overall scale: True
```

Both work on **one position at a time**, so they behave identically in training and use, whatever the batch ([[Layer Normalization]]).

RMSNorm was proposed in [2019](https://arxiv.org/abs/1910.07467) and is used in LLaMA and many later models.

## Reading the two vectors

LayerNorm subtracts the mean first, so its output is centred: −1.342 to 1.342, mean 0. RMSNorm keeps the sign and ordering of the input around zero, and its mean here is 0.913. Multiplying the input by a positive number changes neither output. Adding the same constant to every entry leaves LayerNorm's output unchanged but changes RMSNorm's. In practice the difference in quality is small, and the saving is one pass over the numbers at every sublayer of every layer.

## Practise

<details><summary>Which learned parameter does RMSNorm usually drop besides the mean subtraction?</summary>
The bias b.
</details>

## Key terms

* **Root mean square:** the square root of the average of the squares.
