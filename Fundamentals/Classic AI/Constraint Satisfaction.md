A **constraint satisfaction problem** asks for a value for each of several variables so that every restriction holds: colours for a map, times for a timetable, digits for a sudoku. Because the problem has visible structure, a solver can rule out huge numbers of possibilities without trying them.

**You need:** [[Search]].

## The three ingredients

* **Variables:** the things to decide.
* **Domains:** the values each may take.
* **Constraints:** combinations that are not allowed.

Colouring a map of Australia so that no two neighbouring regions share a colour: the variables are the seven regions, each domain is {red, green, blue}, and each shared border is a constraint.

![The regions of Australia drawn as points joined where they share a border. South Australia touches five others; Tasmania touches none.](_figures/australia.svg)

## Backtracking

Assign variables one at a time. As soon as a constraint is broken, undo the last choice and try the next. This is depth-first search that abandons bad branches early.

Two improvements matter a great deal:

* **Forward checking:** after each choice, remove the now-impossible values from neighbours. If any neighbour has nothing left, back up immediately.
* **Choose the most constrained variable next** (fewest values left). If something is going to fail, find out early.

```python
NEIGHBOURS = {"WA": "NT SA", "NT": "WA SA Q", "SA": "WA NT Q NSW V",
              "Q": "NT SA NSW", "NSW": "Q SA V", "V": "SA NSW", "T": ""}
NEIGHBOURS = {k: v.split() for k, v in NEIGHBOURS.items()}

def solve(order, check, smart):
    tries = 0
    def backtrack(chosen, domains):
        nonlocal tries
        if len(chosen) == len(order):
            return chosen
        left = [v for v in order if v not in chosen]
        var = min(left, key=lambda v: len(domains[v])) if smart else left[0]
        for colour in domains[var]:
            tries += 1
            if any(chosen.get(n) == colour for n in NEIGHBOURS[var]):
                continue
            new = dict(domains)
            if check:
                for n in NEIGHBOURS[var]:
                    new[n] = [c for c in new[n] if c != colour]
                if any(not new[n] for n in NEIGHBOURS[var] if n not in chosen):
                    continue
            result = backtrack({**chosen, var: colour}, new)
            if result:
                return result
    answer = backtrack({}, {v: ["red", "green", "blue"] for v in order})
    return answer, tries

order = ["WA", "Q", "T", "V", "NT", "NSW", "SA"]      # an awkward order on purpose
for name, check, smart in [("plain", False, False), ("forward checking", True, False), ("both", True, True)]:
    answer, tries = solve(order, check, smart)
    print(f"{name:17} {tries:3} values tried")
print(answer)
```

```output
plain              11 values tried
forward checking    7 values tried
both                7 values tried
{'WA': 'red', 'NT': 'green', 'SA': 'blue', 'Q': 'red', 'NSW': 'green', 'V': 'red', 'T': 'red'}
```

On seven regions the differences are small in absolute terms. On a timetable with thousands of variables they separate seconds from never.

## Reading the counts

Plain backtracking tried 11 values and forward checking 7. The four saved were choices whose failure could be seen at once from an empty list of colours nearby, without exploring further.

## Looking further ahead

Forward checking looks one step. **Arc consistency** goes on: whenever a domain shrinks, it rechecks the neighbours of that variable, and so on until nothing changes. The best-known version is the AC-3 algorithm. Easy sudokus can be solved by this kind of propagation alone, without any guessing.

## Where it is used

Timetabling, rostering, register allocation in compilers, circuit verification and product configuration. A closely related problem, **satisfiability** (can these true/false variables be set so that a logical formula holds?), has very fast general solvers that handle millions of variables, although in the worst case no efficient method is known.

## Quick check

<details><summary>Why is South Australia a good first choice?</summary>
It has the most neighbours, so fixing it constrains the most other regions and exposes dead ends early.
</details>

<details><summary>Can this map be coloured with two colours?</summary>
No. Western Australia, the Northern Territory and South Australia all border each other, so they need three.
</details>

## Key terms

* **Constraint satisfaction problem:** variables, domains and constraints.
* **Backtracking:** undoing the latest choice when it leads to a dead end.
* **Forward checking:** pruning neighbours' values after each choice.
* **Arc consistency:** every value has a compatible partner in each neighbouring variable.
