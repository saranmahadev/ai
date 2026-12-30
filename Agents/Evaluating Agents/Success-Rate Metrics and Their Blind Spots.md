"70% success" hides how **consistent** the agent is, how close the failures were and how bad they were.

**You need:** [[Agent Benchmarks and Task Suites]].

## What an average hides

Two agents at 70% may be very different. One always fails the same 30% of tasks: predictable, and you can avoid those. The other fails any task 30% of the time: nothing is safe. Repeating each task several times tells them apart.

## One success is not reliability

pass@k asks if **any** of k attempts succeeds; pass^k asks if **all** do:

```python
for p in (0.9, 0.7):
    for k in (1, 4, 8):
        print(f"per try {p:.0%}, k={k}: pass@{k} {1 - (1 - p) ** k:6.1%}   pass^{k} {p ** k:6.1%}")
```

```output
per try 90%, k=1: pass@1  90.0%   pass^1  90.0%
per try 90%, k=4: pass@4 100.0%   pass^4  65.6%
per try 90%, k=8: pass@8 100.0%   pass^8  43.0%
per try 70%, k=1: pass@1  70.0%   pass^1  70.0%
per try 70%, k=4: pass@4  99.2%   pass^4  24.0%
per try 70%, k=8: pass@8 100.0%   pass^8   5.8%
```

(Assuming independent tries.) Customers meet pass^k. The [τ-bench](https://arxiv.org/abs/2406.12045) authors (2024) introduced it and reported pass^8 under 25% in their retail setting.

## Reading the table

At 90% per try, which sounds good, eight tries all succeed only 43% of the time. At 70% it is under 6%. A customer service agent handles the same request type thousands of times, so the pass^k column is closer to what people experience. The pass@k column matters only when you can tell a good result from a bad one and pick it, as with code that has tests.

## Also hidden

A failure that did nothing and one that deleted data both count as one. Report **severity**, partial progress, and results per task type, with the number of tasks: 7 out of 10 is very uncertain ([[How Much to Trust a Test Score]]).

## Practise

<details><summary>Which matters for an agent that issues refunds?</summary>
Consistency and the harm of wrong actions, not best-of-k.
</details>

## Key terms

* **pass^k:** the chance that all of k independent attempts succeed.
