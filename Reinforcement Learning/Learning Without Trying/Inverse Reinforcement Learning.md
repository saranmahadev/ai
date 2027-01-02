[[Imitation Learning|Copying]] an expert gives you their moves. It doesn't give you their **reasons**, so it cannot tell you what to do in a situation they never met. **Inverse reinforcement learning** turns the problem round: from the behaviour, work out the reward that would explain it. With the reward in hand, you can plan anywhere.

**You need:** [[Imitation Learning]] and [[Rewards, States and Policies]].

## Why the reward is the better thing to steal

A driver's demonstrations show a hundred junctions. The **reason** behind all of them — get there soon, stay in the lane, don't frighten anyone — is shorter than the behaviour, and it carries over to the hundred and first junction.

It is also the honest answer to a common situation: you know a good outcome when you see it, and you cannot write the reward down.

## Many rewards explain the same behaviour

The catch comes first. If the expert always goes right, is it because right is worth more, or because left is forbidden, or because everything is worth the same and they like right? A reward of zero everywhere explains **every** behaviour, since nothing is then better than anything else.

So you need a rule for choosing among the explanations. The usual one: prefer the reward under which the expert's behaviour is as far ahead of the alternatives as possible, while staying as undecided as it can be about everything else.

## Matching what they collected

Here is the idea in its simplest useful form. Describe each route by a few **features**: how much time, how much fuel, how close to pedestrians. Then look for weights such that the expert's route scores best, and adjust them whenever something else wins.

```python
import numpy as np
routes = {                   # (minutes, near-misses)
    "motorway":   np.array([30.0, 3.0]),
    "main road":  np.array([34.0, 1.0]),
    "short cut":  np.array([26.0, 6.0]),
    "back lanes": np.array([44.0, 0.0])}
names = list(routes); F = np.stack([routes[n] for n in names])
expert = names.index("main road")                                  # this is what the driver does, again and again

w = np.zeros(2)
for step in range(4000):
    scores = F @ w
    p = np.exp(scores - scores.max()); p /= p.sum()                 # how often these weights would pick each route
    w += 0.02 * (F[expert] - p @ F)                                 # push towards what the expert collected
print("learned weights (minutes, near-misses):", w.round(3))
print("so one near-miss is worth about", round(w[1] / w[0], 1), "minutes")
print("scores:", {n: round(float(v), 2) for n, v in zip(names, F @ w)}, "→ picks", names[int((F @ w).argmax())])
```

```output
learned weights (minutes, near-misses): [-1.029 -4.523]
so one near-miss is worth about 4.4 minutes
scores: {'motorway': -44.44, 'main road': -39.51, 'short cut': -53.89, 'back lanes': -45.28} → picks main road
```

Both weights come out negative: these are costs. And the ratio between them is the thing worth having. It says what the driver's behaviour implies about an exchange rate that the driver never stated.

You can check it by hand. They prefer the main road to the back lanes, which saves 10 minutes and costs 1 near-miss, so a near-miss is worth less than 10 minutes to them. They prefer it to the motorway, which would save 4 minutes and cost 2 near-misses, so a near-miss is worth more than 2. The recovered number sits in that window, which is all the demonstrations can pin down.

Now you have something the demonstrations never gave you. Add a fifth route, and you can score it.

## Where it goes wrong

* **Only as good as the features.** If "near-misses" is not among them, no weights can explain why the driver avoids the short cut, and the method will invent some other reason. The choice of features is where the real work is.
* **Experts are not optimal.** They are tired, they take habits, they were avoiding a pothole you cannot see. Methods that assume perfection break on this; the better ones assume the expert is only **mostly** right.
* **It is expensive.** The honest version solves the forward problem again for every candidate reward.
* **Several experts, several rewards.** Average two drivers with different styles, and you may get a style that neither has.

## The relative you have already met

Train a **discriminator** to tell the expert's behaviour from your agent's, and let the agent try to fool it. The discriminator's opinion acts as the reward. That is adversarial imitation, and it is the same machinery as a [[Generative Adversarial Networks|generative adversarial network]], with behaviour in place of pictures.

And the idea appears far from robots. Learning a **reward model** from human comparisons, and then training against it, is inverse reinforcement learning in everything but name, as the [[LLMs]] course shows. The warnings carry over too: a learned reward can be gamed by the policy that is trained on it.

## Practise

<details><summary>Why can a reward of zero everywhere explain any set of demonstrations?</summary>
If nothing is better than anything else, every behaviour is optimal, including the expert's. A useful method must rule this out.
</details>

<details><summary>You recover a reward from a surgeon's movements, and use it on a different machine. What must hold?</summary>
The features must mean the same on both. A reward written in terms of "distance to the tissue" carries over; one written in terms of motor currents does not.
</details>

## Key terms

* **Inverse reinforcement learning:** recovering a reward function from observed behaviour.
* **Feature matching:** choosing weights so that the agent collects what the expert collected.
* **Reward model:** a learned stand-in for a reward that nobody can write down.
