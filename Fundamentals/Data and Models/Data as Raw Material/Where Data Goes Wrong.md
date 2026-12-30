A model learns whatever pattern is in its data, including patterns put there by how the data was collected. Most disappointing models are not failures of the learning method. They are faithful copies of a flawed sample.

**You need:** [[Data as Raw Material]].

## A sample that is not the world

In 1936 the magazine *Literary Digest* polled millions of people and predicted that Alf Landon would beat Franklin Roosevelt for the US presidency. Roosevelt won by a landslide. The list of people polled and the people who chose to reply did not look like the electorate. A huge sample could not repair that.

A small simulation shows the same effect. Suppose 60% of a town supports a plan, but supporters are half as likely to answer a survey as opponents:

```python
import random
random.seed(1)

def survey(n, reply_if_for, reply_if_against):
    answers = []
    while len(answers) < n:
        supports = random.random() < 0.60
        if random.random() < (reply_if_for if supports else reply_if_against):
            answers.append(supports)
    return sum(answers) / n

for n in (100, 100_000):
    print(f"n={n:>7,}  fair: {survey(n, 0.5, 0.5):.0%}   skewed: {survey(n, 0.3, 0.6):.0%}")
```

```output
n=    100  fair: 60%   skewed: 41%
n=100,000  fair: 60%   skewed: 43%
```

The fair survey closes in on 60% as it grows. The skewed one closes in, just as confidently, on the wrong answer. **More data reduces random error, not bias.**

## Why size does not rescue a skewed sample

Each extra reply is drawn the same lopsided way, so a hundred thousand of them agree very precisely on the wrong share. Only changing who gets asked, or correcting for who answers, moves the number.

## Five common faults

| Fault | Example | What the model does | A check |
| --- | --- | --- | --- |
| **Unrepresentative sample** | a face dataset of mostly pale faces | works badly on everyone else | compare the data's make-up with the people who will use it |
| **Wrong labels** | a dog photo tagged "cat" | learns the mistakes, or is marked wrong when right | re-label a random sample yourself |
| **Missing values** | income left blank, more often by some groups | treats the blank as meaningful, or drops those people | count blanks, and ask why they are blank |
| **Leakage** | a "date account closed" column when predicting who will leave | scores brilliantly, then fails in use | ask whether each fact is known at prediction time |
| **Drift** | shopping data from before a pandemic | slowly gets worse | keep measuring after launch |

Label errors are common even in well-known research datasets. A 2021 study by Northcutt, Athalye and Mueller estimated an average of at least 3.3% wrong labels across the test sets of ten widely used ones.

## Questions to ask before using a dataset

1. Who or what is in it, and who is missing?
2. When and how was it collected?
3. Who assigned the labels, and how often do two people agree?
4. Would each column really be available when the model is used?
5. Are you allowed to use it for this purpose?

Harms that follow from skewed data are the subject of [[Where AI Goes Wrong]].

## Sources

* Peverill Squire, *Why the 1936 Literary Digest Poll Failed*, Public Opinion Quarterly, 1988.
* Curtis Northcutt, Anish Athalye and Jonas Mueller, [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://arxiv.org/abs/2103.14749), 2021.

## Key terms

* **Sampling bias:** the collected examples differ systematically from those the model will meet.
* **Leakage:** training data containing information that will not be available in real use.
* **Drift:** the world changing after the data was collected.
