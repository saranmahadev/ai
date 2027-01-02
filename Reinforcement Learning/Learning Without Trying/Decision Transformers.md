Here is a strange idea that works. Take your records, and write each one as a sequence: *the return I want, the state, the action; the return I still want, the next state, the next action*. Train a plain sequence model to predict the next token. To use it, write down a **high** return you would like, and read off the action.

**You need:** [[Offline Reinforcement Learning]] and [[Self-Attention from Scratch]].

## No values, no Bellman equation

Everything so far estimated values and improved a policy against them. This throws all of that away. There is no bootstrapping, no maximum over next actions, no target network. It is ordinary supervised learning on text-like sequences ([Chen and others, 2021](https://arxiv.org/abs/2106.01345)).

The trick is the **return-to-go**: at each step, the total reward that actually followed in that record. During training, the model sees what the outcome turned out to be, so it learns what actions go with good outcomes and what actions go with bad ones. At use time, you simply ask for a good one.

```python
import numpy as np
rng = np.random.default_rng(0)

# a tiny world: three doors, different payoffs; records come from a careless player
payoff = {"left": 1.0, "middle": 5.0, "right": 3.0}
doors = list(payoff)
records = [(d, payoff[d] + rng.normal(0, 0.4)) for d in rng.choice(doors, 4000, p=[0.5, 0.2, 0.3])]

# "train": for each asked-for return, which action tends to follow in the records?
def act(wanted, tolerance=0.5):
    near = [d for d, got in records if abs(got - wanted) < tolerance]
    return max(set(near), key=near.count) if near else "none"

for wanted in (1, 3, 5, 9):
    choice = act(wanted)
    print(f"ask for {wanted}: take the {choice:7} door" + (f"   truly pays {payoff[choice]}" if choice in payoff else "   nothing in the records pays that"))
print("what the records mostly contain:", max(doors, key=[d for d, _ in records].count))
```

```output
ask for 1: take the left    door   truly pays 1.0
ask for 3: take the right   door   truly pays 3.0
ask for 5: take the middle  door   truly pays 5.0
ask for 9: take the none    door   nothing in the records pays that
what the records mostly contain: left
```

The records are dominated by the worst door, and the model still picks the best one when you ask for 5. You conditioned on an outcome, and it returned the behaviour that went with it.

The last row shows the limit. Ask for 9, and nothing in the records pays that much. The answer is not a better action; there is no evidence at all.

## What it is good at

* **One model, many goals.** Ask for a fast route or a careful one, from the same weights.
* **Mixed-quality records.** Bad episodes are not wasted; they teach what leads to a low return.
* **Long stretches.** Attention reaches back over hundreds of steps, where a recurrent value function would struggle.
* **It inherits the toolbox.** Everything the [[Transformers]] course later says about training sequence models applies here.

## Where it fails

* **It cannot stitch.** Suppose no single record reaches the goal, but one record covers the first half of the route and another the second. A value-based method joins them, because values propagate backwards through the shared state. A model that predicts "what followed in the records" does not, unless something in training shows the join.
* **Asking for too much.** A return that never occurred is a request for something unseen. Some versions are far too confident here.
* **Chance.** In a world where the same action sometimes pays 100 by luck, asking for 100 selects the **lucky** records, not the good actions. The cure is to ask for what is achievable on average, not for the best that ever happened.
* **Nothing is explored.** Like all offline methods, it is bounded by the records ([[Offline Reinforcement Learning]]).

## Why it matters beyond robots

This was the clearest demonstration that control can be treated as sequence prediction. The same move — write the problem as tokens, condition on what you want, predict the rest — shows up whenever a language model is asked to plan or to use tools. And the same weakness shows up with it: such models repeat the shapes of behaviour they were shown, and joining two halves of a solution that nobody ever wrote down remains hard.

## Practise

<details><summary>Why does the model need the return-to-go at every step, and not only at the start?</summary>
After some reward has already been collected, what remains to be earned has changed. The remaining amount is what should drive the next action.
</details>

<details><summary>Your records come from an expert who always scores about 80. What should you ask for at use time?</summary>
About 80, perhaps a little more. Asking for 200 takes you outside everything the model has seen.
</details>

## Key terms

* **Return-to-go:** the total reward that followed from a point in a recorded episode.
* **Conditioning on an outcome:** asking for a result and reading off the action that usually precedes it.
* **Stitching:** combining parts of different episodes into a better route than either.
