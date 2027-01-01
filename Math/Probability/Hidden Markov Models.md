You often cannot see the thing you care about, only its effects: not the illness but the fever, not the word but the sound. A **hidden Markov model** works out the hidden story from the visible clues, using the fact that the hidden thing changes slowly.

**You need:** [[Markov Chains]] and [[Bayes Theorem]].

## A machine behind a wall

A machine is either *healthy* or *worn*. You cannot see it, but every hour you hear it run *quiet* or *rattle*. Three lists of numbers describe the situation:

* how it **starts**: healthy 80% of the time;
* how it **moves**: a healthy machine stays healthy for the next hour with probability 0.9, and a worn one stays worn with 0.8 (a repair may happen);
* what you **hear**: a healthy machine rattles 10% of the time, a worn one 70%.

The hidden state follows a Markov chain. Each sound depends only on the state at that moment. That is the whole model.

![Hidden states in a row, each leading to the next; under each one, the sound it produces.](_figures/hmm.svg)

## How likely is it worn, right now?

Hour by hour, do two things: let the belief **drift** according to the chain, then **correct** it with the new sound by Bayes' rule.

```python
import numpy as np
states = ["healthy", "worn"]
start = np.array([0.8, 0.2])
move = np.array([[0.9, 0.1], [0.2, 0.8]])                       # row: now, column: next hour
hear = {"quiet": np.array([0.9, 0.3]), "rattle": np.array([0.1, 0.7])}
sounds = "quiet quiet rattle quiet quiet rattle rattle quiet rattle".split()

belief = start * hear[sounds[0]]
belief /= belief.sum()
beliefs = [belief]
for s in sounds[1:]:
    belief = (belief @ move) * hear[s]                          # drift, then correct
    belief /= belief.sum()
    beliefs.append(belief)
for hour, (s, b) in enumerate(zip(sounds, beliefs), 1):
    print(f"hour {hour}: {s:6} → worn {b[1]:.0%}")
```

```output
hour 1: quiet  → worn 8%
hour 2: quiet  → worn 6%
hour 3: rattle → worn 53%
hour 4: quiet  → worn 23%
hour 5: quiet  → worn 11%
hour 6: rattle → worn 60%
hour 7: rattle → worn 88%
hour 8: quiet  → worn 46%
hour 9: rattle → worn 84%
```

Compare the two lone "quiet" sounds near the rattles. At hour 4 a quiet hour brings the belief from 53% down to 23%. At hour 8, in the middle of much rattling, the same quiet sound leaves it at 46%. The same clue means different things in different company, and the chain is what carries the company along.

## What is the whole story?

A different question: of all possible histories, which **one** best explains all nine sounds? There are 2⁹ = 512 of them, and the number doubles every hour. The **Viterbi algorithm** avoids the list. The best story ending in "worn" at hour 5 must go through the best story ending somewhere at hour 4, so only one best story per state needs to be kept.

```python
score, came_from = np.log(start * hear[sounds[0]]), []
for s in sounds[1:]:
    options = score[:, None] + np.log(move)                     # from each state, to each state
    came_from.append(options.argmax(0))
    score = options.max(0) + np.log(hear[s])
path = [int(score.argmax())]
for back in reversed(came_from):
    path.append(int(back[path[-1]]))
print("sounds:", " ".join(f"{s:7}" for s in sounds))
print("story: ", " ".join(f"{states[i]:7}" for i in reversed(path)))
```

```output
sounds: quiet   quiet   rattle  quiet   quiet   rattle  rattle  quiet   rattle
story:  healthy healthy healthy healthy healthy worn    worn    worn    worn
```

The rattle at hour 3 is explained as a healthy machine making an odd noise, and the quiet at hour 8 as a worn machine having a good hour. One breakdown explains everything. Changing state costs probability, so the best story does not change its mind for a single clue.

Logarithms are used because the product of many small probabilities soon becomes too small for the computer ([[Overflow and Underflow]]).

## Where the numbers come from

If someone recorded the true states, count: how often did healthy become worn, how often did worn rattle? If not, they can still be learned from the sounds alone, by guessing the states, counting, and repeating until nothing changes. That is the Baum–Welch algorithm, a case of expectation–maximisation, which [[Machine Learning]] covers. It finds *some* good explanation, which need not be the one you had in mind.

## Where it is used, and where it stops

For thirty years this was how computers recognised speech, with sounds as clues and words as hidden states, and it is still used to find genes in DNA. Rabiner's [tutorial](https://doi.org/10.1109/5.18626) (1989) is the classic introduction.

Its weakness is its memory: one step. In "the keys to the old cabinet **are** missing", the verb depends on a word five places back, and the chain has long forgotten it. You can enlarge the state to hold more, and the number of states explodes. Networks that learn what to remember took over for that reason. Where the data is small, the states are few and you need to explain the result, this model is still a good choice.

## Practise

<details><summary>If a healthy machine and a worn one rattled equally often, what would the sounds tell you?</summary>
Nothing. The correction step would multiply both states by the same number, and the belief would follow the chain alone.
</details>

<details><summary>Why can the most likely state at each hour, taken separately, give an impossible story?</summary>
Each is chosen without regard to its neighbours, so two in a row may be a change that the chain gives probability 0. Viterbi scores the whole path.
</details>

## Key terms

* **Hidden state:** the thing you want to know and cannot see.
* **Emission probability:** the chance of each clue, given the hidden state.
* **Viterbi algorithm:** finding the single most likely sequence of hidden states.
