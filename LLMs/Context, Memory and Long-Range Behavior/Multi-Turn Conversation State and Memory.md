A chat model remembers nothing between calls. Each turn, the application sends the history again.

**You need:** [[Context Rot and Lost-in-the-Middle Effects]].

![Each request contains the instructions, a summary of old turns, recent turns and the new message.](_figures/memory.svg)

## Where the state lives

The model holds nothing between calls; everything it "remembers" is what your application puts in the request. That gives you full control, and full responsibility for what gets dropped.

## The cost of full replay

```python
system, per_turn = 500, 300
total = 0
for turn in range(1, 41):
    sent = system + per_turn * turn
    total += sent
    if turn in (1, 10, 40):
        print(f"turn {turn:2}: {sent:6,} tokens sent, {total:7,} in all")
```

```output
turn  1:    800 tokens sent,     800 in all
turn 10:  3,500 tokens sent,  21,500 in all
turn 40: 12,500 tokens sent, 266,000 in all
```

The total grows with the **square** of the number of turns.

## Summarise the old, keep the recent

```python
def compact(history, keep=6):
    old, recent = history[:-keep], history[-keep:]
    summary = f"[summary of {len(old)} earlier turns]" if old else ""
    return ([summary] if summary else []) + recent

history = [f"turn {i}" for i in range(1, 21)]
print(compact(history))
```

```output
['[summary of 14 earlier turns]', 'turn 15', 'turn 16', 'turn 17', 'turn 18', 'turn 19', 'turn 20']
```

A model writes the summary. It keeps the cost bounded, and loses whatever it left out, so store important facts (names, decisions, constraints) separately and add them back explicitly.

```bench
id: conversation-memory-cost
title: Replay or summarise
fallback: Compare tokens sent per turn under full replay and summarisation.
```

## Reading the totals

Turn 10 sends 3,500 tokens and turn 40 sends 12,500, but the running total goes from 21,500 to 266,000: four times the turns, over twelve times the tokens billed. After compaction the request holds one summary and the last six turns, whatever the conversation's length. Ask what would hurt to lose, for instance "the user is allergic to nuts" said at turn 3, and keep such facts in their own store rather than trusting the summary.

## Memory across sessions

"Memory" in an assistant is usually stored text retrieved into the prompt ([[Agents]]). People should be able to see, correct and delete it.

## Practise

<details><summary>A user corrected a fact 30 turns ago and the assistant forgot. Why might that be?</summary>
The correction was summarised away or cut from the history.
</details>

## Key terms

* **Compaction:** replacing old turns with a shorter summary.
