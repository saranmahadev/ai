**Estimation** gets an answer that is close enough, fast. A **sanity check** asks whether an answer could be right at all. Together they catch the errors that matter most: a wrong unit, a slipped decimal, an impossible value.

**You need:** [[Scientific Notation and Scale]] and [[Rounding, Absolute Value and Modulo]].

## The habit

Before running a calculation, say roughly what the answer should be. If the result differs by a factor of ten, you have found a mistake before it did any harm. Without a prior guess, any number looks plausible.

## Round first

Use friendly numbers: 4,872 × 19.6 ≈ 5,000 × 20 = 100,000. The exact value is about 95,000. If your program says 9,500, a digit has gone missing.

## A checklist

* **Limits.** A probability lies from 0 to 1. A distance is not negative. A variance is not negative.
* **Units.** Both sides of a sum must be in the same unit; rates multiplied by times give amounts.
* **Extremes.** What should happen with zero data, or a huge input? Does the formula agree?
* **Bounds.** Find something the answer must exceed and something it cannot.
* **Known baselines.** A 10-class guesser gets about 10%. A new model at 9% is broken, not weak.
* **Too good.** 99.9% on a hard problem usually means the answer leaked into the inputs.

Units are not a formality. NASA lost the Mars Climate Orbiter in 1999 after ground software supplied figures in English units to a system expecting metric ones.

## Fermi estimates

Break an unknown quantity into factors you can guess. How long would it take to read the text a large model is trained on, say 10¹³ word pieces?

```python
tokens = 1e13
words = tokens * 0.75                     # a rough rule for English
minutes = words / 250                     # a quick reader
years = minutes / (60 * 24 * 365)
print(f"{years:,.0f} years of reading without sleep")
```

```output
57,078 years of reading without sleep
```

Every input is rough, yet the conclusion (tens of thousands of years) is solid.

## Checking code

The same checks can live in a program, so that nonsense stops early.

```python
def check_probabilities(p):
    assert all(0 <= x <= 1 for x in p), "a probability is outside 0..1"
    assert abs(sum(p) - 1) < 1e-9, "probabilities do not add to 1"
    return "ok"

print(check_probabilities([0.7, 0.2, 0.1]))
try:
    check_probabilities([0.7, 0.4])
except AssertionError as problem:
    print("caught:", problem)
```

```output
ok
caught: probabilities do not add to 1
```

A useful first test for a new classifier with K balanced classes: before any training, its loss should be close to ln K, the loss of an even guess. With 10 classes that is about 2.30. A starting loss of 25 points to a bug.

## Practise

<details><summary>A report says precision 0.90, recall 0.95, F1 0.50. Possible?</summary>
No. F1, the harmonic mean, always lies between the two values it combines.
</details>

<details><summary>A model has 350 million 4-byte parameters. Your tool reports 1.4 MB. Right?</summary>
No: 3.5 × 10⁸ × 4 = 1.4 × 10⁹ bytes, which is 1.4 GB.
</details>

<details><summary>Accuracy rose from 90% to 95%. Did errors fall by about 5%?</summary>
They halved, from 10% to 5%.
</details>

## Sources

* NASA, [Mars Climate Orbiter](https://science.nasa.gov/mission/mars-climate-orbiter/).

## Key terms

* **Fermi estimate:** a rough answer built by multiplying rough factors.
* **Sanity check:** a quick test that a result is possible.
