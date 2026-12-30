Break a goal into subgoals, and each subgoal again, so that no single decision has too many options.

**You need:** [[Goal Decomposition into Subtasks]].

## Why it helps

```python
actions, depth = 36, 3
flat = actions ** depth
print(f"flat search over {actions} actions, {depth} steps: {flat:,} sequences")
groups, per_group = 4, 9                              # 36 actions organised into 4 groups of 9
hier = (groups * per_group) * depth
print(f"choose a group, then an action, at each step: about {depth * (groups + per_group)} options examined, not {actions * depth}")
```

```output
flat search over 36 actions, 3 steps: 46,656 sequences
choose a group, then an action, at each step: about 39 options examined, not 108
```

```bench
id: hierarchical-task-planning
title: Flat or nested
fallback: Change the number of subtasks and their size.
```

## The idea is old

Hierarchical task network planners in classical AI did this with hand-written methods ([[Search]]). With models, the decomposition is generated, which is flexible and less reliable.

## Risks

A wrong decision **high up** wastes everything beneath it, and information can be lost between levels. Check high-level choices first.

## Practise

<details><summary>How should a subagent report back?</summary>
With the result and what it could not do, concisely, not its whole transcript.
</details>

## Key terms

* **Subgoal:** an intermediate target that serves the main goal.
