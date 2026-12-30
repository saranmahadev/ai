Several agents answer, **read each other's answers** and revise, or one argues against another.

**You need:** [[Supervisor-Orchestrator Patterns|Supervisor/Orchestrator Patterns]].

## Why it might help

A second solver may take another route and expose a slip; a critic told to find faults looks for what the author overlooked. Reading a competing argument is new information within the context, which is more than rereading your own.

## What the research says

[Du and others (2023)](https://arxiv.org/abs/2305.14325) report that model instances debating over several rounds improved maths and factual answers. It costs agents × rounds calls:

```python
for agents, rounds in ((1, 1), (3, 2), (5, 3)):
    print(f"{agents} agents, {rounds} rounds: {agents * rounds:2} calls")
```

```output
1 agents, 1 rounds:  1 calls
3 agents, 2 rounds:  6 calls
5 agents, 3 rounds: 15 calls
```

Compare with spending the same calls on independent votes or one longer attempt.

```bench
id: debate-adversarial-check
title: Argue and revise
fallback: Step through rounds in which agents challenge each other's answers.
```

## Setting one up

Let each agent answer **independently first**, or the first answer anchors the rest. Then share answers and ask for specific errors, not general opinions. Stop after a fixed number of rounds, and decide the result by a stated rule (majority, a judge, or a test).

An **adversarial** version assigns sides: one builds, one attacks, as in reviewing code for security faults. It is useful when a miss is costly. The attacker will usually find *something*, so someone must judge whether it matters.

## Ways it fails

Agents agreeing with the most confident voice; all sharing the same mistake, because they are the same model; long argument with no evidence. Debate helps most when something can be **checked**.

## Practise

<details><summary>Three copies of a model agree. How much evidence is that?</summary>
Less than three independent experts: their errors are correlated.
</details>

## Key terms

* **Critic:** an agent whose job is to find faults.
