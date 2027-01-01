An agent benchmark is a set of tasks, a world to do them in, and a way to **check** what the agent changed. It shows how agents compare on those tasks, not how one will do on yours.

**You need:** [[Anatomy of an Agent Architecture]].

*Last reviewed January 2027.*

## What makes agents harder to evaluate

To test a model that answers questions, you compare its answer with the right one. An agent asked to cancel an order has no "right answer" to compare. It **changes things**, it can take many routes to the same result, and it may take a different one each time.

So an agent benchmark needs four parts:

1. an **environment** to act in, such as a copy of a shop's database;
2. a **task** written as a person would say it;
3. a **reset**, so every attempt starts from the same world;
4. a **grader** that inspects the world afterwards.

![Reset the world, let the agent act, then grade the world it leaves behind, not the message it writes.](_figures/benchmark-loop.svg)

## Check the state, not the words

The grader is where most of the trouble lives. Here are three attempts at "cancel order 7", graded in two ways: by reading the agent's final message, and by looking at the database.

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

Reading the message passes all three: a score of 100%. The true score is one in three. The second attempt did nothing and said otherwise. The third did the job and also cancelled somebody else's order, which is why a grader must check what should **not** have changed as well as what should.

## Well-known benchmarks

| Benchmark | Tasks | Checked by |
| --- | --- | --- |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | fix real issues in code repositories | the project's tests |
| [WebArena](https://arxiv.org/abs/2307.13854) | tasks on realistic websites | resulting state, or the answer for look-up tasks |
| [OSWorld](https://arxiv.org/abs/2404.07972) | desktop tasks on real operating systems | resulting state |
| [τ-bench](https://arxiv.org/abs/2406.12045) | serve a simulated customer under company rules | final database state |

None of them takes the agent's word that an action was done.

## How a good benchmark goes bad

SWE-bench Verified, a hand-checked subset of 500 SWE-bench tasks, was for a while the headline number for coding agents. In February 2026 OpenAI [stopped reporting it](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) and gave two reasons, which apply to any benchmark:

* **The grader was wrong.** They audited tasks that models often failed, and found that at least 59% of those had tests that rejected correct solutions. Past a certain point, a higher score meant guessing what the tests wanted.
* **The answers had leaked.** The tasks come from public repositories, which are also training data. A model can remember a fix instead of working it out.

Both get worse with time. A new benchmark separates agents by ability; an old one increasingly separates them by exposure.

## Reading someone else's score

Ask when it was measured, how many attempts each task was given, what it cost, and which **harness** (the program around the model) was used. The same model in two harnesses can score very differently, so a result belongs to the pair.

Then use the benchmark for what it can do: narrowing a long list of candidates to a short one. To choose from the short list, test on your own tasks ([[Build a Task Suite]]).

## Practise

<details><summary>Why check what should not have changed?</summary>
An agent can reach the goal while breaking something else, and a grader that looks only at the goal will call that a success.
</details>

<details><summary>A new agent scores five points higher on a three-year-old public benchmark. What else could explain it besides ability?</summary>
Its model may have seen the tasks or their solutions in training; it may have had more attempts, a bigger budget or a better harness; or it may have adapted to faults in the grader.
</details>

## Key terms

* **Task suite:** a collection of tasks with graders.
* **Harness:** the program around a model that runs its loop, tools and limits.
* **Contamination:** test material that appeared in the training data.
