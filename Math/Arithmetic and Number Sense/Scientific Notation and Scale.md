**Scientific notation** writes a number as a value between 1 and 10 times a power of ten: 6,000,000 is 6 × 10⁶ and 0.00042 is 4.2 × 10⁻⁴. It keeps the size of a number in plain view, which matters when sizes differ by a factor of a trillion.

**You need:** [[Exponents and Roots]].

## Why keep the size in front

The numbers 6,000,000 and 600,000 look alike at a glance and differ tenfold. Written as 6 × 10⁶ and 6 × 10⁵, the difference is the first thing you see.

## Count the places

The exponent is how far the decimal point moved: positive for large numbers, negative for small ones. Each step is one **order of magnitude**, a factor of ten.

To multiply, multiply the fronts and add the exponents; to divide, divide and subtract. Then tidy so the front is between 1 and 10:

(4 × 10⁵) × (3 × 10²) = 12 × 10⁷ = 1.2 × 10⁸

## In code

```python
print(f"{34500:.2e}  {0.0072:.1e}")
print(1.2e8, 4.2e-4)
print(1e-200 * 1e-200)
```

```output
3.45e+04  7.2e-03
120000000.0 0.00042
0.0
```

`e8` means "times 10⁸". The last line shows a hard limit: a computer's decimals cannot go much below 10⁻³²³, so the product silently becomes zero. That is why models that multiply many probabilities add their [[Logarithms]] instead.

## Scales worth knowing

| Quantity | Rough size |
| --- | --- |
| Typical learning rate | 10⁻⁵ to 10⁻¹ |
| Parameters in a small vision network | 10⁶ to 10⁸ |
| Parameters in a large language model | 10⁹ to 10¹² |
| Operations per second of one modern accelerator | 10¹⁴ to 10¹⁵ |
| Seconds in a year | 3 × 10⁷ |

The model and hardware rows are orders of magnitude only, and they age.

## Prefixes

| Prefix | Decimal | Binary cousin |
| --- | --- | --- |
| kilo | 10³ | kibi: 2¹⁰ = 1,024 |
| mega | 10⁶ | mebi: 2²⁰ |
| giga | 10⁹ | gibi: 2³⁰ |
| tera | 10¹² | tebi: 2⁴⁰ |

The difference grows with size: a gibibyte is about 7% more than a gigabyte. Tools are not always careful about which they mean.

## A worked example

How much memory do the weights of a 7-billion-parameter model need?

```python
params = 7e9
for name, bytes_each in (("32-bit", 4), ("16-bit", 2), ("8-bit", 1)):
    print(f"{name:6}: {params * bytes_each / 1e9:4.0f} GB = {params * bytes_each / 2**30:4.1f} GiB")
```

```output
32-bit:   28 GB = 26.1 GiB
16-bit:   14 GB = 13.0 GiB
8-bit :    7 GB =  6.5 GiB
```

Storing each number with fewer bits, **quantisation**, is how large models are squeezed onto small machines. Running a model needs more memory than its weights alone.

## Quick check

<details><summary>How many times bigger is 10⁻³ than 10⁻⁷?</summary>
10⁴, ten thousand times.
</details>

## Key terms

* **Order of magnitude:** a factor of ten.
* **E-notation:** `3e5` for 3 × 10⁵.
