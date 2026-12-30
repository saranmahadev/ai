**Layer normalisation** uses the same formula as batch normalisation but computes mean and variance **across the features of one example**. It needs no batch and behaves the same in training and testing.

**You need:** [[Batch Normalization]] and [[Vector Operations]].

## The same sum, a different direction

Picture a table with one row per example and one column per feature. Batch norm takes its mean and variance down a column, so an example's result depends on its neighbours. Layer norm takes them along a row, so it depends only on itself.

## Which axis

```python
import numpy as np
x = np.array([[1.0, 2, 3, 6], [10, 20, 30, 60], [-1, 0, 1, 4]])       # 3 examples, 4 features

batch = (x - x.mean(axis=0)) / x.std(axis=0)
layer = (x - x.mean(axis=1, keepdims=True)) / x.std(axis=1, keepdims=True)
print("batch norm (down columns)\n", np.round(batch, 2))
print("layer norm (along rows)\n", np.round(layer, 2))
```

```output
batch norm (down columns)
 [[-0.49 -0.59 -0.63 -0.67]
 [ 1.39  1.41  1.41  1.41]
 [-0.91 -0.82 -0.78 -0.75]]
layer norm (along rows)
 [[-1.07 -0.53  0.    1.6 ]
 [-1.07 -0.53  0.    1.6 ]
 [-1.07 -0.53  0.    1.6 ]]
```

Layer norm turns all three rows into the same values, because they differ only in overall level and scale, which it removes.

```python
alone = x[:1]
print(np.round((alone - alone.mean(axis=1, keepdims=True)) / alone.std(axis=1, keepdims=True), 2))
```

```output
[[-1.07 -0.53  0.    1.6 ]]
```

One example gives the same answer on its own.

## Reading the two tables

In the layer-norm result all three rows are identical, although the originals differed: each was a shifted and scaled copy of the others, and that is exactly what layer norm throws away. If the overall level of an example carries information you need, this discards it.

## Choosing

| Normalisation | Statistics over | Typical use |
| --- | --- | --- |
| batch | examples | convolutional networks, large batches |
| layer | features of one example | Transformers, recurrent networks |
| group | groups of channels | vision with small batches |
| instance | one channel of one image | style transfer |

[[Transformers]] mostly use layer normalisation or its cheaper variant RMSNorm, since sentences vary in length and generation runs one item at a time.

Sources: [Ba, Kiros and Hinton, 2016](https://arxiv.org/abs/1607.06450); group normalisation, [Wu and He, 2018](https://arxiv.org/abs/1803.08494).

## Practise

<details><summary>Does batch size affect layer normalisation?</summary>
No.
</details>

## Key terms

* **Group normalisation:** normalising within groups of channels of one example.
