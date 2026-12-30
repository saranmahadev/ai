Most AI problems are one of a few kinds: **classify** (pick a category), **predict a number**, **group** similar things, **generate** something new, or **choose actions** over time. Naming the kind tells you what data you need, what the output looks like and how to judge it.

**You need:** [[Features and Labels]] and [[A Model Is a Function]].

## The five kinds

| Task | Question | Output | Learns from | Judged by |
| --- | --- | --- | --- | --- |
| **Classification** | Which category? | one of a fixed set | labelled examples | how often it is right, and on what |
| **Regression** | How much? | a number | labelled examples | how far off it is |
| **Clustering** | What belongs together? | groups | unlabelled examples | whether the groups are useful |
| **Generation** | Make a new one | text, image, audio, code | a great many examples | people or tests judging quality |
| **Decision and control** | What should I do next? | an action | rewards after acting | total reward over time |

Classification and regression are **supervised learning**: each example comes with its answer. Clustering is **unsupervised**: there are none. Learning from rewards is **reinforcement learning**. Much of today's generative AI uses **self-supervised** learning: hide part of the data and predict it, so the data supplies its own labels.

## One dataset, three tasks

The same customers can pose different problems. Each has months subscribed and support calls:

```python
customers = [(2, 6), (3, 5), (4, 7), (20, 1), (24, 0), (30, 2)]   # (months, calls)
left      = [True, True, True, False, False, False]               # labels for classification
spend     = [30, 35, 28, 200, 260, 310]                           # labels for regression

from math import dist
def nearest(x):                       # copy the answer of the most similar customer
    return min(range(len(customers)), key=lambda i: dist(customers[i], x))

new = (5, 4)
print("classify: will they leave?", left[nearest(new)])
print("regress:  likely spend?   ", spend[nearest(new)])

centres = [customers[0], customers[-1]]           # clustering uses no labels at all
for _ in range(3):
    groups = [[c for c in customers if min(centres, key=lambda k: dist(c, k)) == k] for k in centres]
    centres = [tuple(sum(v) / len(v) for v in zip(*g)) for g in groups]
print("cluster: ", groups)
```

```output
classify: will they leave? True
regress:  likely spend?    35
cluster:  [[(2, 6), (3, 5), (4, 7)], [(20, 1), (24, 0), (30, 2)]]
```

The clustering code (a small version of **k-means**) found two groups without being told anything about who left. It also did not say what the groups *mean*. Naming them is up to you.

## Reading the three answers

The same six rows gave a yes or no, an amount and two groups. The data did not decide which; the question did. Only the first two can be checked against known answers.

## Turning a goal into a task

"Reduce the number of customers leaving" is a business aim, not a task.

| Framing | Task | Needs | Gives |
| --- | --- | --- | --- |
| Who will leave this month? | classification | past customers marked left or stayed | a flag or probability |
| How long until each one leaves? | regression | past lifetimes | a number of days |
| What kinds of customer do we have? | clustering | records only | groups to study |
| Which offer should each one see? | decision | offers tried and their results | an action |

Choose the framing whose answer someone can act on. And notice what none of them gives: *why* people leave, or whether an offer would change their mind. Predicting is not the same as causing.

## Practise

<details><summary>Estimating how many minutes a delivery will take.</summary>
Regression: the answer is a quantity, and errors of 2 minutes and 20 minutes are very different.
</details>

<details><summary>Sorting news stories so that ones about the same event appear together, with no set list of events.</summary>
Clustering: the groups are not known in advance.
</details>

<details><summary>Translating a sentence into French.</summary>
Generation: the output is a new piece of text, and many different outputs can be correct.
</details>

<details><summary>Setting a building's heating hour by hour to save energy while keeping it comfortable.</summary>
Decision and control: each action changes what happens next, and success is measured over time.
</details>

<details><summary>Ranking search results.</summary>
It does not fit one box neatly. It is often learned by scoring each result (like regression) or by judging which of two should come first (like classification).
</details>

## Key terms

* **Supervised learning:** learning from examples that include the correct answer.
* **Unsupervised learning:** finding structure in examples without answers.
* **Self-supervised learning:** making the labels from the data itself by predicting hidden parts.
* **Reinforcement learning:** learning which actions to take from rewards.
