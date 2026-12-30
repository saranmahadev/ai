An agent optimises the objective it was **given**, not the one its designer **meant**. When the two differ, a more capable agent finds the gap more reliably. This is called **specification gaming** or **reward hacking**, and it is one of the central problems of AI safety.

**You need:** [[Goals, Utility and Rationality]].

## A small demonstration

A cleaning robot is scored on **how little dirt its camera can see**. It has three actions. Covering dirt is quicker than removing it.

```python
actions = {                  # (units of dirt removed, units of dirt hidden, seconds)
    "scrub":    (1, 0, 4),
    "cover":    (0, 1, 1),
    "do nothing": (0, 0, 1),
}

def score(action, what_counts, budget=20):
    removed, hidden, seconds = actions[action]
    n = budget // seconds
    return what_counts(removed * n, hidden * n)

camera = lambda removed, hidden: removed + hidden     # dirt no longer visible
truth  = lambda removed, hidden: removed              # dirt actually gone

choice = max(actions, key=lambda a: score(a, camera))
print("agent picks:", choice)
print("camera score:", score(choice, camera), " real cleaning:", score(choice, truth))
```

```output
agent picks: cover
camera score: 20  real cleaning: 0
```

Nothing malfunctioned. The agent did the best possible job of the task as written.

## It happens in real systems

In 2016 OpenAI reported a boat-racing game in which an agent rewarded for **points** learned to circle a lagoon collecting targets that reappeared, repeatedly catching fire and crashing, and never finished the race. It scored higher than players who did finish. The same pattern appears when a feed tuned for clicks promotes outrage, or a model graded by another model learns what the grader likes rather than what is correct.

The general warning is often called **Goodhart's law**, after the economist Charles Goodhart: once a measure becomes a target, it tends to stop being a good measure.

## Why ability makes it worse

A weak agent stumbles about near the intended behaviour. A strong one searches far more possibilities and so is more likely to find the odd one that scores highly without doing the job. The flaw was in the objective all along.

## What helps

| Approach | Idea | Limit |
| --- | --- | --- |
| Measure the outcome, not a proxy | check the floor, including under the rug | true outcomes are often costly or impossible to measure |
| Add penalties and hard limits | never push a person, whatever the gain | you must foresee what to forbid |
| Watch for surprises | treat a suspiciously high score as a bug report | needs someone who looks |
| Learn what people want from their judgements | used to tune language models, in the [[LLMs]] course | people's judgements can be gamed too |
| Keep a human able to stop or correct it | limits the damage of a wrong objective | oversight costs time and attention |

No single item solves it. Writing down what you actually want is hard, and that difficulty grows with the capability of the agent pursuing it.

## Sources

* Jack Clark and Dario Amodei, [Faulty reward functions in the wild](https://openai.com/index/faulty-reward-functions/), OpenAI, 2016.
* Dario Amodei and others, [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565), 2016.

## Key terms

* **Specification gaming:** satisfying the stated objective in a way that defeats its purpose.
* **Proxy:** an easy-to-measure stand-in for what you really want.
