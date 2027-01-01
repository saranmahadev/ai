When models began to score above 90% on the standard knowledge tests, researchers asked experts everywhere for the hardest questions they could write. The result is **Humanity's Last Exam**. It is a good test, and the story of its errors is at least as instructive.

**You need:** [[Benchmark Suites (MMLU, HELM, BIG-bench)]].

*Last reviewed January 2027.*

## Why a new exam

A test on which everyone gets 92% cannot tell anyone apart. Popular ones such as MMLU had reached that point. So in 2025 a large group of specialists [put together](https://arxiv.org/abs/2501.14249) 2,500 questions from dozens of subjects: reading an inscription in an ancient script, a detail of hummingbird anatomy, a hard piece of mathematics.

Three rules shaped it:

* the answer is **short and checkable**;
* it cannot be found by a quick search;
* questions that the leading models of the day **could already answer** were thrown out.

At first, leading models scored in single figures or little more.

## The second score

The exam also asks each model how sure it is, and compares that with how often it is right. Early models were badly off: wrong most of the time, and confident.

```python
def calibration_gap(answers):
    """Average distance between stated confidence and real success, grouped by confidence."""
    groups = {}
    for sure, right in answers:
        groups.setdefault(sure, []).append(right)
    return sum(len(g) * abs(s - sum(g) / len(g)) for s, g in groups.items()) / len(answers)

boaster = [(0.9, 1)] * 10 + [(0.9, 0)] * 90                                  # always 90% sure, right 10% of the time
honest = [(0.9, 1)] * 5 + [(0.1, 0)] * 90 + [(0.1, 1)] * 5                   # right just as often
for name, a in (("boaster", boaster), ("honest", honest)):
    print(f"{name:8} right {sum(r for _, r in a) / len(a):.0%}   gap between confidence and truth {calibration_gap(a):.0%}")
```

```output
boaster  right 10%   gap between confidence and truth 80%
honest   right 10%   gap between confidence and truth 5%
```

Both are right 10% of the time. The second knows which 5 answers to offer and when to say "probably not". On questions at the edge of knowledge, that is the more useful colleague by far.

## When the answer key is wrong

In July 2025 the research organisation FutureHouse [went through](https://www.futurehouse.org/research/hle-exam) the chemistry and biology questions and compared them with published evidence. They concluded that about 29% had answers in conflict with it. The exam's own team did a follow-up and put the share of problem questions at about 18% for a sample in those fields. Corrected and verified versions have appeared since.

How can experts get so much wrong? Look again at the third rule. Questions were **kept if the models failed them**. A model fails for one of two reasons: the question is hard, or the answer key is mistaken. Filtering by failure collects both kinds.

```python
questions, wrong_key = 10_000, 0.03                       # before filtering, 3% of the keys are wrong
solves = 0.90                                             # models solve most good questions
good_kept = questions * (1 - wrong_key) * (1 - solves)    # sound questions they fail
bad_kept = questions * wrong_key                          # with a wrong key, a right answer also counts as a failure
print(f"before filtering: {wrong_key:.0%} of keys wrong")
print(f"after keeping only what models fail: {bad_kept / (good_kept + bad_kept):.0%} wrong")
```

```output
before filtering: 3% of keys wrong
after keeping only what models fail: 24% wrong
```

(The figures are invented to show the effect.) A small error rate becomes a large one, with nobody having been careless. **Any** test made by keeping what models get wrong has this problem, including one you build yourself out of production failures.

It also puts a ceiling on the score. If one key in ten is wrong, a perfect expert gets 90%, and a model that gets more has learned the mistakes.

## What a score means

* It measures **narrow, expert, closed** questions. It says nothing about planning, long tasks or good judgement.
* Compare models on the **same version** of the exam, and check whether they could search the web.
* The questions are public. Newer models may have read them. A private set is held back to check for that.

The name was a flourish. Harder tests have followed, as they always do. What replaces it is less a harder quiz than a different kind of test: work that takes hours and has a result someone can use ([[Agents]]).

## Practise

<details><summary>You build a test from 200 customer questions that your chatbot got wrong. What should you check first?</summary>
That the expected answers are right. Some "failures" will be cases where the chatbot was correct and the record was not.
</details>

<details><summary>Two models score 20%. One says it is 90% sure of each answer, the other about 20%. Which would you rather use?</summary>
The second. Its confidence tells you when to rely on it and when to ask someone else.
</details>

## Key terms

* **Calibration:** agreement between how sure a model says it is and how often it is right.
* **Adversarial filtering:** keeping only the questions that current models fail.
