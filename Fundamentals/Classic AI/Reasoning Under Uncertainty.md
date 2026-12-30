Logic says a statement is true or false. Real evidence is rarely so clean: sensors misfire, symptoms have many causes. **Probability** lets a system say how strongly it believes something, and a **Bayesian network** makes that practical by recording which things depend directly on which.

**You need:** [[Logic and Knowledge Representation]] and [[Partial Observability and Belief States]].

## Where rules break down

"If the alarm rings, there is a burglary" is false, because earthquakes and faults set it off too. Adding exceptions never ends. Instead, say how likely each thing is.

## The burglar alarm

This example is from Judea Pearl, who developed Bayesian networks in the 1980s. You are at work. A burglary or a small earthquake can set off your alarm. Two neighbours, John and Mary, may ring you if they hear it.

![Burglary and earthquake both point to alarm; alarm points to John calls and Mary calls.](_figures/alarm-network.svg)

The arrows say what directly influences what. John does not care *why* the alarm rang, so there is no arrow from burglary to John. That saving matters: five yes/no facts have 32 combinations, needing 31 numbers, while the network needs 10.

| Quantity | Probability |
| --- | --- |
| burglary | 0.001 |
| earthquake | 0.002 |
| alarm, given both / burglary only / earthquake only / neither | 0.95 / 0.94 / 0.29 / 0.001 |
| John calls, given alarm / no alarm | 0.90 / 0.05 |
| Mary calls, given alarm / no alarm | 0.70 / 0.01 |

## Asking a question

Both neighbours call. How likely is a burglary? Add up the probability of every possible world that matches the evidence, and see what share of it includes a burglary.

```python
from itertools import product

def p(event, true_probability):
    return true_probability if event else 1 - true_probability

def joint(b, e, a, j, m):
    alarm = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}[b, e]
    return (p(b, 0.001) * p(e, 0.002) * p(a, alarm)
            * p(j, 0.90 if a else 0.05) * p(m, 0.70 if a else 0.01))

def burglary_given(**evidence):
    totals = {True: 0.0, False: 0.0}
    for values in product([True, False], repeat=5):
        world = dict(zip("beajm", values))
        if all(world[k] == v for k, v in evidence.items()):
            totals[world["b"]] += joint(*values)
    return totals[True] / (totals[True] + totals[False])

print(f"before any news:          {burglary_given():.3f}")
print(f"John calls:               {burglary_given(j=True):.3f}")
print(f"both call:                {burglary_given(j=True, m=True):.3f}")
print(f"both call, and a quake:   {burglary_given(j=True, m=True, e=True):.3f}")
```

```output
before any news:          0.001
John calls:               0.016
both call:                0.284
both call, and a quake:   0.003
```

Two things here surprise people.

* **Even with both calls, burglary is under 30%.** Burglaries are so rare that false alarms and other causes remain more likely. Ignoring how rare something is to begin with is called the **base-rate fallacy**.
* **Learning of an earthquake lowers the chance of burglary.** The earthquake explains the alarm, so the other cause is no longer needed. This is **explaining away**.

## Reading the four numbers

John's call raises the chance of burglary sixteen-fold, from 0.001 to 0.016, because he sometimes calls with no alarm. Mary agreeing takes it to 0.284. Learning of a quake drops it to 0.003: the alarm is now accounted for.

## The cost

Adding up all worlds doubles with each new variable. Exact methods exploit the network's structure to avoid most of the repeated work, and for large networks approximate methods sample random worlds instead. In general, exact inference is computationally hard.

## Where this leads

Bayes' rule itself is treated in the Math course, and much of [[Machine Learning]] consists of estimating probabilities like these from data instead of asking an expert for them.

## Sources

* Judea Pearl, *Probabilistic Reasoning in Intelligent Systems*, Morgan Kaufmann, 1988.

## Quick check

<details><summary>Why is there no arrow from earthquake to Mary?</summary>
Once you know whether the alarm rang, the earthquake tells you nothing more about whether Mary will call.
</details>

## Key terms

* **Bayesian network:** variables joined by arrows showing direct influence, each with a table of probabilities.
* **Base rate:** how common something is before any evidence.
* **Explaining away:** confirming one cause lowers belief in another.
