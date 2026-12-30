A **fraction**, a **decimal** and a **percentage** are three ways of writing one quantity, and a **ratio** compares two quantities. Moving between them without stumbling is the everyday skill behind probabilities, accuracy scores and rates.

**You need:** [[Numbers and Their Kinds]].

## One share, three costumes

3/4 means three of four equal parts. Divide to get the decimal, 0.75, and multiply by 100 for the percentage, 75%. Multiplying top and bottom by the same number changes nothing: 3/4 = 6/8 = 75/100.

A **ratio** compares parts to parts. Flour to sugar 2 : 1 means flour is **two thirds** of the mixture, not one half.

## The rules

| Operation | Rule | Example |
| --- | --- | --- |
| Add, same bottom | add the tops | 1/5 + 2/5 = 3/5 |
| Add, different bottoms | make the bottoms match | 1/2 + 1/3 = 3/6 + 2/6 = 5/6 |
| Multiply | tops together, bottoms together | 2/3 × 3/4 = 1/2 |
| Divide | multiply by the flipped fraction | 1/2 ÷ 1/4 = 2 |

"Of" means multiply: a third of three quarters is 1/3 × 3/4 = 1/4.

## Percentage change

Change is measured **relative to where you started**.

```python
def change(before, after):
    return (after - before) / before

print(f"80 -> 88:  {change(80, 88):+.0%}")
print(f"88 -> 80:  {change(88, 80):+.1%}")

value = 100
for step in (+0.5, -0.5):
    value *= 1 + step
    print(value)
```

```output
80 -> 88:  +10%
88 -> 80:  -9.1%
150.0
75.0
```

Going up 50% and then down 50% does not return to the start, because the second percentage is of a bigger number. For the same reason, changes **multiply**; they do not add.

When the quantity is itself a percentage, keep two phrases apart. Accuracy rising from 80% to 88% is **8 percentage points**, and a **10%** relative rise.

## Why up and down do not cancel

Start with 100. Up 50% gives 150. Down 50% takes half of **150**, leaving 75. The two percentages look equal but are shares of different amounts.

## Two averages that differ

A model is right on 9 of 10 cats and 500 of 1,000 dogs.

```python
cats, dogs = (9, 10), (500, 1000)
print("average of the two rates:", (cats[0] / cats[1] + dogs[0] / dogs[1]) / 2)
print("overall rate:            ", round((cats[0] + dogs[0]) / (cats[1] + dogs[1]), 3))
```

```output
average of the two rates: 0.7
overall rate:             0.504
```

Both are correct answers to different questions. The first treats cats and dogs as equally important (a **macro average**), the second treats every picture equally (a **micro average**). Always ask which one a report means.

## Reading the two averages

The model is excellent on cats (0.9) and poor on dogs (0.5). The macro average, 0.7, gives the 10 cats as much say as the 1,000 dogs. The micro average, 0.504, is close to the dog figure because dogs are nearly all the pictures.

## Quick check

<details><summary>Error falls from 4% to 3%. Describe the change two ways.</summary>
One percentage point, or a 25% reduction in errors.
</details>

<details><summary>Spam to real mail is 1 : 4. What fraction of all mail is spam?</summary>
1/5.
</details>

## Key terms

* **Ratio:** a comparison of one amount with another.
* **Percentage point:** the plain difference between two percentages.
* **Relative change:** the difference divided by the starting value.
