Image networks grew from a few layers to hundreds. Each landmark contributed an idea that is still in use.

**You need:** [[Padding, Stride and Pooling]] and [[Filters, Feature Maps and Channels]].

| Network | Year | Idea |
| --- | --- | --- |
| [LeNet-5](http://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf) | 1998 | convolution and pooling, trained end to end, reading digits |
| AlexNet | 2012 | depth, ReLU, dropout, GPUs; a large jump on ImageNet |
| [VGG](https://arxiv.org/abs/1409.1556) | 2014 | only small 3×3 filters, stacked |
| [GoogLeNet](https://arxiv.org/abs/1409.4842) | 2014 | several filter sizes in parallel, 1×1 to save compute |
| [ResNet](https://arxiv.org/abs/1512.03385) | 2015 | skip connections; 152 layers |
| [MobileNet](https://arxiv.org/abs/1704.04861) | 2017 | separable convolutions for phones |
| [EfficientNet](https://arxiv.org/abs/1905.11946) | 2019 | scale depth, width and resolution together |
| [ConvNeXt](https://arxiv.org/abs/2201.03545) | 2022 | modern training and design, competitive with vision Transformers |

## Reading the history

Each row removed an obstacle: AlexNet showed depth could be trained with more data and GPUs, VGG that small filters suffice, GoogLeNet and MobileNet that compute could be cut, ResNet that very deep networks could be optimised at all.

## Two small filters beat one large one

Two 3×3 layers see a 5×5 region, with fewer weights and an extra non-linearity.

```python
C = 64
print("one 5×5:", 5 * 5 * C * C, "   two 3×3:", 2 * 3 * 3 * C * C)
```

```output
one 5×5: 102400    two 3×3: 73728
```

## Where VGG-16 keeps its weights

```python
layers = [64, 64, "pool", 128, 128, "pool", 256, 256, 256, "pool", 512, 512, 512, "pool", 512, 512, 512, "pool"]
conv, c, size = 0, 3, 224
for l in layers:
    if l == "pool":
        size //= 2
    else:
        conv += (9 * c + 1) * l
        c = l
dense = sum((a + 1) * b for a, b in ((c * size * size, 4096), (4096, 4096), (4096, 1000)))
print(f"convolutions {conv:,}\ndense layers {dense:,}\ntotal        {conv + dense:,}")
```

```output
convolutions 14,714,688
dense layers 123,642,856
total        138,357,544
```

Nearly 90% sits in the dense layers. Later designs replaced them with global average pooling.

## Why the dense layers were dropped

VGG-16 puts 123.6 of its 138 million parameters in three dense layers, mostly in the first, which connects every position of the last feature maps to thousands of units. Averaging each channel to one number removes nearly all of that.

## Separable convolutions

Filter each channel on its own, then mix with 1×1:

```python
k, cin, cout = 3, 128, 256
print("standard:", k * k * cin * cout, "  separable:", k * k * cin + cin * cout)
```

```output
standard: 294912   separable: 33920
```

## Practise

<details><summary>Why did ResNet matter beyond images?</summary>
Skip connections are now used in very deep networks of all kinds, including Transformers.
</details>

## Key terms

* **Depthwise separable convolution:** per-channel filtering followed by 1×1 mixing.
