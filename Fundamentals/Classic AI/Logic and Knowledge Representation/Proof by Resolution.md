**Resolution** is a single inference rule that is enough to prove anything that follows in propositional logic. To show that a statement follows from what you know, assume it is false and derive a contradiction.

**You need:** [[Logic and Knowledge Representation]].

## Everything as clauses

A **clause** is a list of alternatives joined by *or*. "If it rains the ground gets wet" (`rain → wet`) says the same as "it did not rain, or the ground is wet": `¬rain ∨ wet`. The symbol `¬` means *not* and `∨` means *or*. Any statement of propositional logic can be rewritten as a set of clauses.

## The rule

If one clause contains `x` and another contains `¬x`, combine what is left of both:

```text
   ¬rain ∨ wet        rain
   ───────────────────────
            wet
```

The reasoning: `x` is either true or false, so one of the two remainders must hold. When both remainders are empty, you have derived the **empty clause**: a contradiction.

## A proof

Given: rain makes the ground wet; wet ground is slippery; it is raining. Is it slippery?

Add the **opposite** of the goal (`¬slippery`) and look for a contradiction:

| Step | Combine | Result |
| --- | --- | --- |
| 1 | `¬wet ∨ slippery` with `¬slippery` | `¬wet` |
| 2 | `¬rain ∨ wet` with `¬wet` | `¬rain` |
| 3 | `rain` with `¬rain` | empty: contradiction |

So "slippery" must be true.

## Why assume the opposite

Deriving forwards may produce endless true statements that are not the one you want. Assuming the goal is false gives the search a target: any contradiction will do, and it shows that the assumption cannot hold.

## A prover in twenty lines

```python
def negate(lit):
    return lit[1:] if lit.startswith("~") else "~" + lit

def follows(knowledge, goal):
    clauses = {frozenset(c.split()) for c in knowledge} | {frozenset([negate(goal)])}
    while True:
        new = set()
        for a in clauses:
            for b in clauses:
                for lit in a:
                    if negate(lit) in b:
                        rest = (a - {lit}) | (b - {negate(lit)})
                        if not rest:
                            return True                    # contradiction found
                        if not any(negate(x) in rest for x in rest):
                            new.add(frozenset(rest))
        if new <= clauses:
            return False                                   # nothing more can be derived
        clauses |= new

knowledge = ["~rain wet", "~wet slippery", "rain"]         # each string is one clause; ~ means not
for goal in ["slippery", "rain", "cold"]:
    print(f"{goal:9} follows: {follows(knowledge, goal)}")
```

```output
slippery  follows: True
rain      follows: True
cold      follows: False
```

`cold` does not follow. Note what that means: not that it is warm, only that nothing here says either way.

## What it guarantees, and what it costs

Resolution is **sound** (it never proves something that does not follow) and, used to search for a contradiction, **complete** (if the goal follows, it will find the proof). J. Alan Robinson introduced it in 1965 for first-order logic, where clauses have variables and are matched by unification.

The price is search: the number of clauses can grow exponentially. In first-order logic a proof is found if one exists, but if none exists the search may run for ever.

## Sources

* J. A. Robinson, *A Machine-Oriented Logic Based on the Resolution Principle*, Journal of the ACM, 1965.

## Key terms

* **Clause:** alternatives joined by *or*.
* **Resolution:** combining two clauses that contain a statement and its opposite.
* **Sound:** proves only what follows.
* **Complete:** can prove everything that follows.
