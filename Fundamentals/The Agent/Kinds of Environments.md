Some AI problems are easy and others are brutal, and much of the difference lies in the **environment**. A handful of questions about it, such as whether the agent can see everything and whether anything is left to chance, predict which techniques a problem will need.

**You need:** [[Agents and Environments]], [[PDA Loop]] and [[State and Representation]].

## Seven questions

These distinctions come from Russell and Norvig's textbook.

| Question | Easier | Harder | What the harder case demands |
| --- | --- | --- | --- |
| Can the agent see everything relevant? | fully observable | partly observable | memory and beliefs |
| Does an action have one certain result? | deterministic | stochastic | probabilities and checking |
| Do decisions affect later ones? | episodic | sequential | planning ahead |
| Does the world wait while the agent thinks? | static | dynamic | speed |
| Are states, time and actions countable? | discrete | continuous | approximation and control |
| Does it act alone? | single agent | multi-agent | anticipating others |
| Are the rules of the world known? | known | unknown | learning them by trying |

[[Partial Observability and Belief States]] shows how those beliefs work.

Two of these are easy to confuse. **Observable** is about what the agent can see *now*. **Known** is about whether it understands *how things work*. Solitaire is partly observable (cards face down) with fully known rules. A new video game may show the whole screen while you have no idea what the buttons do.

## What chance does to a plan

The delivery robot needs 8 moves to reach a desk. On a smooth floor each move succeeds. On a slippery one it succeeds 90% of the time, and otherwise the robot stays put.

A robot that follows 8 moves blindly arrives only if all 8 work. A robot that looks after each move simply tries again.

```python
p, moves = 0.9, 8
print(f"blind plan arrives:      {p ** moves:.0%}")
print(f"looking after each move: always arrives, {moves / p:.1f} moves on average")
```

```output
blind plan arrives:      43%
looking after each move: always arrives, 8.9 moves on average
```

A 10% chance of failure per step turns a perfect plan into one that usually fails, while less than one extra move on average fixes it, provided the robot can see where it is. Stochastic environments are why the [[PDA Loop]] matters.

## Where the 43% comes from

Eight independent successes at 0.9 each give 0.9 multiplied by itself eight times, about 0.43. Small chances of failure compound over long sequences, which matters for any agent that acts over many steps.

## Four environments compared

| | Crossword | Chess with a clock | Poker | Taxi driving |
| --- | --- | --- | --- | --- |
| Observable | fully | fully | partly | partly |
| Deterministic | yes | yes | no | no |
| Sequential | yes | yes | yes | yes |
| Static | yes | semi | yes | no |
| Discrete | yes | yes | yes | no |
| Agents | one | two, competing | several | many, mixed |
| Known | yes | yes | yes | mostly |

**Semi-dynamic** means the world does not change while you think, but your score does: a chess clock keeps running.

## Classify these

Decide the hard properties before opening each answer.

<details><summary>Is sorting photos of cats and dogs, one at a time, sequential?</summary>
No, it is episodic: labelling one photo does not change the next. That is a large part of why it is one of the easier settings, although seeing what is in a photo is hard for other reasons.
</details>

<details><summary>Backgammon differs from chess mainly in which property?</summary>
It is stochastic: dice decide which moves are available.
</details>

<details><summary>A chatbot holding a conversation: fully or partly observable?</summary>
Partly. It sees the words but not the person's knowledge, mood or intentions.
</details>

<details><summary>A robot vacuum in a flat with a cat: which properties make it hard?</summary>
Partly observable, stochastic (wheels slip, the cat moves), sequential, dynamic, continuous and multi-agent, and it starts without a map, so parts of the world are unknown.
</details>

## Difficulty is not one number

These properties say which tools you need, not how hard the problem is overall. Go is fully observable, deterministic and discrete, yet stayed beyond computers for decades because of the sheer number of positions. Labelling a single photo is episodic and static, yet took deep learning to do well. Ask both questions: what kind of world is this, and how big is it?

## Key terms

* **Deterministic:** the current state and action fix the next state.
* **Stochastic:** the next state involves chance.
* **Episodic:** each decision stands alone.
* **Sequential:** decisions affect later situations.
* **Dynamic:** the world changes while the agent is deciding.
