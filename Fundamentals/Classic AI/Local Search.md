Plan the seating for a wedding of 120 guests. There is no path to find, and no one cares in which order you thought of it. You only want a **good arrangement**. So start with any, swap two people, keep the swap if it is better, and go on. That is **local search**.

**You need:** [[Search]].

## Only the result counts

[[Search]] and A* look for a **way** to the goal, and remember where they have been. For many problems the way is of no interest: a timetable, the layout of a chip, the order of stops for a delivery van. And the number of possibilities is hopeless. 120 guests can be seated in more ways than there are atoms in the universe.

Local search remembers just **one** state, the current one. It looks at its neighbours, the states one small change away, and moves to a better one. This is called **hill climbing**.

## The false summit

It has one famous weakness. Walk uphill in fog, and you will stop on top of the first small hill. Every step from there leads down, so you believe you have arrived.

Here a van must visit 30 places. One small change means reversing a stretch of the route.

```python
import math, random
random.seed(3)
places = [(random.random(), random.random()) for _ in range(30)]

def length(route):
    return sum(math.dist(places[a], places[b]) for a, b in zip(route, route[1:] + route[:1]))

def change(route):
    i, j = sorted(random.sample(range(len(route)), 2))
    return route[:i] + route[i:j + 1][::-1] + route[j + 1:]

def climb(steps=20_000):
    route = random.sample(range(30), 30)
    now = length(route)
    for _ in range(steps):
        new = change(route); l = length(new)
        if l < now:
            route, now = new, l
    return now

results = sorted(climb() for _ in range(10))
print("one random route: ", round(length(random.sample(range(30), 30)), 2))
print("ten climbs ended at:", [round(r, 2) for r in results])
```

```output
one random route:  12.54
ten climbs ended at: [4.82, 4.85, 4.88, 4.94, 4.99, 4.99, 5.01, 5.04, 5.06, 5.24]
```

Every climb is far better than a random route. But they stop at different lengths. Most are stuck on a false summit, where no single change helps, although a better route exists.

## Two ways out

**Start again elsewhere.** Climb many times from different places, and keep the best. It is simple, easy to run in parallel, and hard to beat.

**Accept a step back now and then.** When metal is heated and cooled slowly, its atoms settle into a strong order. Cooled fast, it stays brittle. **Simulated annealing** copies this ([Kirkpatrick and others, 1983](https://doi.org/10.1126/science.220.4598.671)). While the "temperature" is high, it often accepts a worse state. As it cools, it grows strict.

```python
def anneal(steps=20_000, hot=0.3, cold=0.001):
    route = random.sample(range(30), 30)
    now = length(route)
    for s in range(steps):
        T = hot * (cold / hot) ** (s / steps)
        new = change(route); l = length(new)
        if l < now or random.random() < math.exp((now - l) / T):
            route, now = new, l
    return now

annealed = sorted(anneal() for _ in range(10))
print("climbing: average", round(sum(results) / 10, 3), " best", round(results[0], 3))
print("annealing: average", round(sum(annealed) / 10, 3), " best", round(annealed[0], 3))
```

```output
climbing: average 4.983  best 4.817
annealing: average 4.855  best 4.82
```

With the same number of steps, a typical run is now better, and the runs agree more closely.

## What decides success

* **The neighbours.** Swapping two stops and reversing a stretch are different sets of small changes, and one may work far better. Think about this before anything else.
* **A quick score.** Thousands of steps mean thousands of scores. Work out only the difference a change makes.
* **Hard rules.** "These two must never sit together" can be a forbidden change, or a large penalty in the score.

## What you don't get

There is no proof. The result may be the best or may not, and the method cannot tell you which. Where you need certainty, or the cheapest path, use A* or a solver ([[Constraint Satisfaction]]). Where a good answer today beats the best one next year, use local search.

You have met the idea's most important relative, or soon will. Training a neural network also starts somewhere, looks at what a small change would do, and steps the better way. The difference is that the slope tells it which change to make.

## Practise

<details><summary>Hill climbing stops after 50 steps. Does that mean the answer is good?</summary>
Only that no single small change improves it. Start again from other places, and compare.
</details>

<details><summary>What happens to simulated annealing at a temperature of zero?</summary>
It never accepts a worse state, and becomes plain hill climbing.
</details>

## Key terms

* **Local search:** improving one current answer by small changes.
* **Local optimum:** an answer that no small change improves, though better ones exist.
* **Simulated annealing:** local search that sometimes accepts worse answers, and does so less and less.
