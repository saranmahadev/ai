Neurons are arranged in **layers**, each feeding the next with no loops. This is the multilayer perceptron (MLP).

**You need:** [[The Artificial Neuron and Activation Functions]] and [[Matrix Multiplication]].

## What a layer does

Each unit in a layer looks at all the outputs of the layer before and forms its own combination. Stacking layers lets later units combine the patterns earlier ones found.

## One layer is a matrix

$$h^{(l)} = f\big(W^{(l)}h^{(l-1)} + b^{(l)}\big)$$

For a batch of n inputs as rows, H has shape (n, units) and the computation is f(HW + b).

```python
import numpy as np
rng = np.random.default_rng(0)
sizes = [784, 128, 64, 10]
layers = [(rng.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b)) for a, b in zip(sizes, sizes[1:])]

H = rng.normal(size=(32, 784))                    # a batch of 32
for i, (W, b) in enumerate(layers, 1):
    H = H @ W + b
    if i < len(layers):
        H = np.maximum(H, 0)
    print(f"layer {i}: weights {W.shape}  output {H.shape}")

print("parameters:", sum(W.size + b.size for W, b in layers))
```

```output
layer 1: weights (784, 128)  output (32, 128)
layer 2: weights (128, 64)  output (32, 64)
layer 3: weights (64, 10)  output (32, 10)
parameters: 109386
```

A layer from a inputs to b outputs has ab + b parameters. The first layer holds most of them.

```bench
id: mlp-forward
title: A forward pass, layer by layer
fallback: Change the inputs and follow the numbers through the layers.
```

## Cost

One forward pass costs about one multiply-and-add per weight per example. Memory must hold the weights and, during training, every layer's outputs.

## Reading the shapes

The batch size, 32, stays in front throughout; only the width changes, 784 to 128 to 64 to 10. The first layer holds 100,480 of the 109,386 parameters, because it connects every pixel to every unit. Doubling the image side would multiply that by four.

## What an MLP ignores

It treats inputs as an unordered list: shuffle the pixels consistently in every image and it learns just as well. Convolutions and attention build in structure that it lacks.

## Practise

<details><summary>Parameters in a layer from 100 to 10?</summary>
1,010.
</details>

## Key terms

* **Width:** units in a layer. **Depth:** number of layers.
