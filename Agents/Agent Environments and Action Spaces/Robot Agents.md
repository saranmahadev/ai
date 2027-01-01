A robot agent's actions are movements. A **vision-language-action model** takes what the camera sees and what a person asked for, and outputs how to move the arm, as one network from picture to motion.

**You need:** [[Simulated and Game Environments]] and [[Vision-Language Models]].

*Last reviewed January 2027.*

![The camera image and the instruction go into one model; out comes a small movement, and then the camera looks again.](_figures/robot.svg)

## What was wrong with the old way

A classic robot is a chain of separate programs: one finds the cup, one plans a path, one moves the joints. Each works well in the factory it was tuned for. Ask for "the cup that isn't chipped" and the first program has no idea what you mean, since it was given a fixed list of objects.

Vision-language models know what "chipped" looks like, from millions of pictures with captions. They have never moved anything. The idea is to start from such a model and teach it movement, so that the robot inherits the general knowledge.

## Writing a movement as words

A language model outputs tokens. To make it move an arm, turn movement **into** tokens. [RT-2](https://arxiv.org/abs/2307.15818) (Google DeepMind, 2023) described each small movement by a handful of numbers (shift in x, y, z; rotation; gripper) and cut each number's range into 256 bins. A movement is then a short string of bin numbers, and predicting it is the next-token problem the model already knows.

```python
import numpy as np

low, high, bins = -0.05, 0.05, 256                      # a step of at most 5 cm each way, in metres

def to_tokens(move):
    return np.clip(((np.array(move) - low) / (high - low) * bins).astype(int), 0, bins - 1)

def to_move(tokens):
    return low + (np.array(tokens) + 0.5) * (high - low) / bins

wanted = [0.0123, -0.0310, 0.0042]                      # right, back, up
tokens = to_tokens(wanted)
print("tokens:    ", tokens.tolist())
print("decoded:   ", to_move(tokens).round(4).tolist())
print(f"worst possible rounding error: {(high - low) / bins / 2 * 1000:.2f} mm")
print("asked for 9 cm, gets:", to_move(to_tokens([0.09])).round(3).tolist())
```

```output
tokens:     [159, 48, 138]
decoded:    [0.0123, -0.0311, 0.0041]
worst possible rounding error: 0.20 mm
asked for 9 cm, gets: [0.05]
```

A fifth of a millimetre is lost to rounding, which hardly matters for picking up a cup. The last line matters more: a movement outside the range is silently **clipped**, so the range must be chosen from real data.

With this, RT-2 could act on instructions its robot data never contained, such as picking up an object that could serve as an improvised hammer. [OpenVLA](https://arxiv.org/abs/2406.09246) (2024) did the same with an open 7-billion-parameter model trained on 970,000 recorded robot episodes.

## The clock does not wait

A chatbot that thinks for a second is fine. An arm moving at 20 cm per second has travelled 20 cm in that second, acting on an old picture.

```python
speed = 0.20                                            # metres per second
for name, hz in (("one large model call per move", 2), ("ten moves per call", 20), ("50 moves per second", 50)):
    print(f"{name:30} {hz:3} moves/s → {speed / hz * 100:4.1f} cm travelled between corrections")
```

```output
one large model call per move    2 moves/s → 10.0 cm travelled between corrections
ten moves per call              20 moves/s →  1.0 cm travelled between corrections
50 moves per second             50 moves/s →  0.4 cm travelled between corrections
```

Two answers are used together. The model predicts a **chunk** of several movements at once, so each slow call covers more time. And the movement part is generated differently: [π₀](https://arxiv.org/abs/2410.24164) (2024) attaches a small network that produces smooth, continuous motion by [[Flow Matching]], instead of one token at a time.

A chunk has its own price: while it plays, the robot is not looking. Long chunks are smooth and blind, short ones alert and jerky. It is [[Open-Loop vs. Closed-Loop Behavior]] again, as a dial.

## Why robots lag behind chatbots

* **Data.** Text was lying around on the internet by the trillion words. Robot movements must be recorded, usually by a person steering a real arm. Nearly a million episodes is large for robotics and tiny by the standards of text.
* **Bodies differ.** A recording from one arm does not fit another with different joints.
* **Mistakes are physical.** There is no undo for a dropped glass, and trying things at random can break the robot or hurt someone.

## Safety belongs outside the network

Limits on speed, force and where the arm may go should be enforced by simple, separate code or hardware, which works whatever the network asks for. It is the same rule as for software agents ([[Guardrails for Agent Actions]]), with more at stake.

## Practise

<details><summary>Why represent movements as tokens at all?</summary>
It lets an existing vision-language model be trained on movement with no change to its design, and keeps what it knows about objects and words.
</details>

<details><summary>A robot misses when the object is moved halfway through its reach. What would you change?</summary>
Shorten the chunk, so that it looks again sooner.
</details>

## Key terms

* **Vision-language-action model (VLA):** a network that maps images and an instruction to robot movements.
* **Action chunk:** several movements predicted together and played one after another.
