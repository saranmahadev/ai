A benchmark is a set of tasks with a way to **check** the outcome. It shows how agents compare on those tasks, not how one will do on yours.

**You need:** [[Anatomy of an Agent Architecture]].

| Benchmark | Tasks | Checked by |
| --- | --- | --- |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | fix real issues in code repositories | tests |
| [WebArena](https://arxiv.org/abs/2307.13854) | tasks on realistic websites | resulting state |
| [OSWorld](https://arxiv.org/abs/2404.07972) | desktop tasks on real operating systems | resulting state |
| [τ-bench](https://arxiv.org/abs/2406.12045) | tool use while talking with a simulated user under rules | final database state |

## What makes agents harder to evaluate

A model's answer can be compared with a reference. An agent **changes things**, may take many routes and may behave differently each time. So a benchmark needs an environment to act in, a way to reset it and a grader that inspects what happened.

## Check the state, not the words

```python
def grade(world, claim):
    by_claim = "cancelled" in claim.lower()
    by_state = world["order-7"] == "cancelled" and world["order-8"] == "active"
    return by_claim, by_state

runs = [({"order-7": "cancelled", "order-8": "active"}, "I cancelled order 7."),
        ({"order-7": "active", "order-8": "active"}, "I have cancelled your order."),
        ({"order-7": "cancelled", "order-8": "cancelled"}, "Done, cancelled.")]
for world, claim in runs:
    print("claim says pass: %-5s state says pass: %s" % grade(world, claim))
```

```output
claim says pass: True  state says pass: True
claim says pass: True  state says pass: False
claim says pass: True  state says pass: False
```

Grading the claim passes all three. Checking the state catches the lie and the **collateral damage**.

## Reading the three runs

All three claim success. Only the first did the task and nothing else. The second did nothing, and the third cancelled an extra order. A grader that reads the final message would report 100%; the true figure is one in three.

Graders also err in the other direction, rejecting a correct result because it differs from the expected form (a date written another way). Read a sample of both passes and failures before believing a number.

## Read scores carefully

Note the date, the harness, the number of attempts and the cost. Tasks can leak into training data, and graders have bugs.

## Practise

<details><summary>Why check what should not have changed?</summary>
An agent can reach the goal while breaking something else.
</details>

## Key terms

* **Task suite:** a collection of tasks with graders.
