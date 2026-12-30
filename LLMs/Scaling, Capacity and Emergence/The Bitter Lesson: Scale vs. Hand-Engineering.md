In 2019 Richard Sutton argued that, over decades, **general methods that use more computation** have beaten methods built on human knowledge of the problem. He called it the [bitter lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html).

**You need:** [[Grokking and Delayed Generalization]].

## The pattern

| Field | Hand-crafted | Displaced by |
| --- | --- | --- |
| chess | evaluation rules | deep search, then learned evaluation |
| speech | phonetic rules | statistical, then neural models |
| vision | designed edge features | learned features |
| language | grammars | large pretrained networks |

## Why general methods win late

Built-in knowledge gives a head start, and also a ceiling: the system cannot learn what contradicts what was built in, or what its designers did not think of. A general method starts worse and keeps improving as computation and data grow, so given enough of both, the lines cross.

## Read it carefully

* It concerns the **long run**. With little compute or data, built-in knowledge often wins.
* The winning methods still contain human choices: architecture, objective, data.
* [[The Convolution Operation|Built-in invariances]] remain useful where they are exactly true.

```python
def engineered(compute):
    return 0.6 + 0.05 * min(compute, 4) / 4          # strong start, low ceiling (illustrative)

def general(compute):
    return compute / (compute + 3)                   # weak start, keeps rising

for c in (1, 4, 16, 64):
    print(f"compute {c:2}: engineered {engineered(c):.2f}, general {general(c):.2f}")
```

```output
compute  1: engineered 0.61, general 0.25
compute  4: engineered 0.65, general 0.57
compute 16: engineered 0.65, general 0.84
compute 64: engineered 0.65, general 0.96
```

## Reading the two columns

The engineered method stops improving at 0.65, reached with 4 units of compute. The general one is far behind at 1 unit (0.25), still behind at 4, ahead at 16 and near 0.96 at 64. Which you should choose depends on **where your budget falls** relative to the crossing, not on the lesson as a slogan. These curves are a simulation built to show the shape.

## The other side

Data is finite, energy costs money, and many real problems have little data. Knowledge of the domain still shapes what to measure, what to feed the model and how to check it.

## Practise

<details><summary>You have 200 labelled examples. Which side of the crossover are you on?</summary>
The left: use knowledge, simple models or a pretrained model.
</details>

## Key terms

* **General method:** one that improves with more computation and assumes little about the problem.
