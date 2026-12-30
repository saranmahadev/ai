Four small operations appear everywhere in code: **rounding**, **floor and ceiling**, **absolute value** (distance from zero) and **modulo** (the remainder, which wraps round like a clock). Each has one trap worth knowing.

**You need:** [[Numbers and Their Kinds]] and [[Order of Operations and Properties]].

## Why ties go to even

If every .5 rounded upwards, a long column of rounded figures would drift high. Sending half the ties down and half up keeps the total about right.

## Down, up, nearest, towards zero

![A number line from minus 3 to 3 showing that floor moves left, ceiling moves right and truncation moves towards zero.](_figures/floor-ceil.svg)

```python
import math
for x in (2.7, -2.7):
    print(f"{x:5}: floor {math.floor(x):3}  ceil {math.ceil(x):3}  truncate {int(x):3}  round {round(x):3}")
print([round(v) for v in (0.5, 1.5, 2.5, 3.5)])
```

```output
  2.7: floor   2  ceil   3  truncate   2  round   3
 -2.7: floor  -3  ceil  -2  truncate  -2  round  -3
[0, 2, 2, 4]
```

Floor and truncation agree for positive numbers and differ for negative ones. And Python rounds a tie to the nearest **even** number, so that ties do not always push upwards. Other languages and spreadsheets may round ties away from zero.

## Absolute value

|x| is the distance from zero, and |a − b| is the distance between two numbers. It lets an error of −1.5 and one of +1.5 count the same.

```python
truth = [10, 10, 10]
guess = [8.5, 11.5, 14]
errors = [g - t for g, t in zip(guess, truth)]
print("plain average:   ", sum(errors) / 3)
print("absolute average:", round(sum(abs(e) for e in errors) / 3, 3))
```

```output
plain average:    1.3333333333333333
absolute average: 2.333
```

The plain average lets errors cancel. Two rules to remember: |ab| = |a||b|, and |a + b| ≤ |a| + |b| (the **triangle inequality**).

## Modulo

a mod n is what is left after taking out whole copies of n: 17 mod 5 = 2, and 14:00 is 2 o'clock because 14 mod 12 = 2.

```python
print(17 // 5, 17 % 5, divmod(17, 5))
print([i % 3 for i in range(8)])
print(-7 % 3, math.fmod(-7, 3))
```

```output
3 2 (3, 2)
[0, 1, 2, 0, 1, 2, 0, 1]
2 -1.0
```

Languages disagree for negative numbers. Python's `%` takes the sign of the divisor; C and Java take the sign of the dividend, as `fmod` does here.

## Reading the two averages

The errors partly cancel in the plain average, 1.33, which understates how far off the predictions are. The average of absolute errors, 2.33, is the typical size of a miss.

## Where these appear

* **Batches:** 1,000 examples in batches of 64 give ⌈1000/64⌉ = 16 batches, the last holding 40.
* **Cycling:** `i % k` deals items into k folds for cross-validation.
* **Quantisation:** rounding weights to a few levels.
* **Losses:** mean absolute error.

## Quick check

<details><summary>You pack 17 items in boxes of 5. How many full boxes, how many left over, how many boxes in all?</summary>
3 full (floor), 2 left (modulo), 4 in all (ceiling).
</details>

## Key terms

* **Floor and ceiling:** the nearest integers below and above.
* **Modulo:** the remainder after division.
* **Absolute value:** distance from zero.
