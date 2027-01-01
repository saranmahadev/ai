If an expert can show you, why rediscover everything by trial and error? Record what the expert sees and does, and train a model to do the same. It is ordinary supervised learning, and it has one famous flaw.

**You need:** [[Policy Gradients]] and [[Distribution Shift]].

## Copying

This is called **behaviour cloning**. Each example is a situation with the expert's action as its label. It needs no reward and no risky experiments.

Let us teach a car to stay in its lane. The expert steers perfectly. We record a drive on a calm day, copy it, and then test the copy on a windy one.

```python
import numpy as np

def expert(offset, heading):
    return float(np.clip(-1.0 * offset - 1.2 * heading, -0.5, 0.5))

def drive(steer, seed, wind, steps=200):
    """Returns the situations met and how long the car stayed on the road."""
    r, offset, heading, seen = np.random.default_rng(seed), 0.0, 0.0, []
    for t in range(steps):
        seen.append((offset, heading))
        heading += steer(offset, heading) + 0.1 * offset + r.normal(0, wind)    # the road slopes away from the middle
        offset += 0.2 * heading
        if abs(offset) > 1:
            return seen, t                                                      # off the road
    return seen, steps

def copy_of_expert(situations):
    S = np.array(situations)
    A = np.array([expert(*s) for s in S])                                       # the expert's action in each
    return lambda o, h: float(A[((S - [o, h]) ** 2).sum(1).argmin()])           # do what was done in the most similar one

def test(steer):
    return np.mean([drive(steer, 100 + s, wind=0.15)[1] for s in range(10)])

calm, _ = drive(expert, 1, wind=0.02)
print(f"expert, windy day:                      {test(expert):4.0f} of 200 steps on the road")
print(f"copy of {len(calm):4} calm situations:          {test(copy_of_expert(calm)):4.0f}")

many = [s for k in range(13) for s in drive(expert, 1 + k, wind=0.02)[0]]
print(f"copy of {len(many):4} calm situations:          {test(copy_of_expert(many)):4.0f}")

mixed = list(calm)
for k in range(3):
    mixed += drive(copy_of_expert(calm), 200 + k, wind=0.15)[0]                 # let the COPY drive, have the expert label it
print(f"copy of {len(mixed):4}, including its own slips: {test(copy_of_expert(mixed)):4.0f}")
```

```output
expert, windy day:                       200 of 200 steps on the road
copy of  200 calm situations:            37
copy of 2600 calm situations:            51
copy of  382, including its own slips:  200
```

The first copy leaves the road after about 37 steps. Thirteen times as many recordings hardly help. Then, with fewer than 400 situations of the **right** kind, it drives like the expert.

## Why copies fail

The expert is never in trouble, so the recordings never show how to **get out of** trouble. The copy makes a small mistake and is now slightly to the side, in a place not in the recordings. There it does something poor, and ends up further away, where it knows even less. Small errors lead to strange places, and strange places to larger errors.

In ordinary supervised learning a mistake on one picture does not change the next one. Here it does. That is the whole difference.

## Ask the expert where the copy went

The cure is in the last line. Let the **copy** drive, and have the expert say what *they* would have done in the situations it got into. Add those to the training data, and repeat. The method is called DAgger ([Ross and others, 2010](https://arxiv.org/abs/1011.0686)).

Other ways to the same end:

* **Disturb the expert** during recording, so that recoveries are in the data.
* **Invent the situations.** An early self-driving project mounted extra cameras looking slightly left and right, and labelled their pictures with a correction.
* **Record people taking over.** When a human driver grabs the wheel, that moment is the most valuable data there is.

## More limits

* **You rarely get better than the teacher,** unless several teachers differ and their errors cancel.
* **Two good answers can average to a bad one.** One expert passes the tree on the left, another on the right. A model that predicts the mean steers into it. Predict a distribution, or choose among options.
* **Copying the wrong reason.** In recordings, drivers brake when the brake light on the dashboard is on. A copy may learn "brake when the light is on", which is the consequence and not the cause.

## Or copy the goal

Instead of the actions, one may try to infer what the expert **wants**, and then pursue that. It is called inverse reinforcement learning. It carries over better to new situations, and is harder, since many goals explain the same behaviour.

## Where it is used

Nearly everywhere a robot learns today, demonstrations come first, and trial and error refines what they taught ([[Agents]] describes models that control robots). The first stage of turning a language model into an assistant is imitation as well: it is trained on answers people wrote.

## Practise

<details><summary>Your cloned drone flies well indoors and crashes in a light breeze. What data would you collect?</summary>
Flights with breeze, and above all recoveries: let the clone fly, and have the pilot give or show the right correction in the situations it gets into.
</details>

<details><summary>Why did 2,600 calm recordings not help?</summary>
They show the same kind of situation again and again. What was missing was not quantity but the situations in which things have already gone a little wrong.
</details>

## Key terms

* **Behaviour cloning:** supervised learning of an expert's actions.
* **DAgger:** collecting the expert's advice in situations the learner itself got into.
