This lesson judges one system the whole way through: decide what matters, build a baseline and a model, choose a threshold, test, then find out who it fails and why. The system passes its first checks and still has a serious fault, which is the normal course of events.

**You need:** [[Thresholds, Costs and Trade-offs]], [[How Much to Trust a Test Score]] and [[Where AI Goes Wrong]].

Run the code blocks in order.

## 1. Say what success means

A courier wants to flag damaged parcels from a "dent score" computed from a photo. Flagged parcels are checked by hand.

* A **miss** sends a broken item to a customer: cost 20.
* A **false alarm** wastes a hand check: cost 1.

So the measure is **cost per parcel**, with recall and precision reported alongside.

## 2. The data

There are two warehouses. Warehouse B opened recently, and its lighting adds glare that looks like denting. The people building the system do not know that yet.

```python
import random, math
random.seed(11)

def parcel(site):
    damaged = random.random() < 0.08
    dent = random.gauss(2.0 if damaged else 0.0, 0.7)
    glare = 1.3 if site == "B" else 0.0
    return dent + random.gauss(glare, 0.3), site, damaged

def batch(n, share_b):
    return [parcel("B" if random.random() < share_b else "A") for _ in range(n)]

train = batch(4000, share_b=0.05)        # past records: B was tiny then
valid = batch(2000, share_b=0.05)
test  = batch(4000, share_b=0.30)        # collected later, after B grew
print("damaged in training data:", sum(y for *_, y in train), "of", len(train))
```

```output
damaged in training data: 317 of 4000
```

## 3. Baselines first

```python
def baseline_costs(data):
    damaged = sum(y for *_, y in data)
    return 20 * damaged / len(data), (len(data) - damaged) / len(data)

never, always = baseline_costs(valid)
print(f"check nothing: {never:.2f} per parcel    check everything: {always:.2f}")
```

```output
check nothing: 1.39 per parcel    check everything: 0.93
```

A useful system must cost less than the cheaper of these.

## 4. Train, then choose the threshold

The model turns a dent score into a probability, trained by [[Training vs Inference|gradient descent]]. The threshold is chosen on the validation set, never on the test set.

```python
def fit(rows):
    w = b = 0.0
    for _ in range(2000):
        gw = gb = 0.0
        for x, _, y in rows:
            error = 1 / (1 + math.exp(-(w * x + b))) - y
            gw += error * x
            gb += error
        w -= gw / len(rows)
        b -= gb / len(rows)
    return lambda x: 1 / (1 + math.exp(-(w * x + b)))

def report(model, threshold, rows):
    hits = sum(1 for x, _, y in rows if y and model(x) >= threshold)
    alarms = sum(1 for x, _, y in rows if not y and model(x) >= threshold)
    misses = sum(y for *_, y in rows) - hits
    return {"recall": hits / (hits + misses), "precision": hits / (hits + alarms),
            "checked": (hits + alarms) / len(rows), "cost": (20 * misses + alarms) / len(rows)}

def choose(model, rows):
    return min((t / 100 for t in range(1, 100)), key=lambda t: report(model, t, rows)["cost"])

def show(name, r):
    print(f"{name:12} recall {r['recall']:4.0%}  precision {r['precision']:4.0%}  checked {r['checked']:4.0%}  cost {r['cost']:.2f}")

model = fit(train)
threshold = choose(model, valid)
print("threshold:", threshold)
show("validation", report(model, threshold, valid))
```

```output
threshold: 0.06
validation   recall  91%  precision  34%  checked  19%  cost 0.25
```

It looks excellent: most damage caught at a fraction of either baseline's cost.

## 5. Test, then look underneath

```python
show("test", report(model, threshold, test))
for site in "AB":
    show("warehouse " + site, report(model, threshold, [r for r in test if r[1] == site]))
```

```output
test         recall  92%  precision  21%  checked  35%  cost 0.39
warehouse A  recall  89%  precision  40%  checked  18%  cost 0.28
warehouse B  recall 100%  precision  10%  checked  71%  cost 0.64
```

The overall cost has risen, and the split shows why. At warehouse B the system sends about seven parcels in ten for a hand check, and nine in ten of those are fine. An average over both sites would have hidden it.

## Why the baselines came first

"Cost 0.39 per parcel" means little alone. Against 0.93 for checking everything it is a large saving, and at warehouse B, with 0.64, a much smaller one. Every score needs something to stand beside.

## 6. Find the cause

Look at what undamaged parcels score at each site:

```python
for site in "AB":
    scores = sorted(x for x, s, y in train if s == site and not y)
    print(f"undamaged at {site}: typical dent score {scores[len(scores) // 2]:.2f}")
```

```output
undamaged at A: typical dent score 0.03
undamaged at B: typical dent score 1.31
```

Sound parcels at B already look dented. The model learned mostly from A, so it reads B's glare as damage.

## 7. Fix it, and test on fresh data

Subtract each site's typical score, which needs no labels, only recent photos. Then retrain and choose the threshold again. The old test set has now shaped the design, so the fix is judged on a **new** one.

```python
def typical(rows, site):
    scores = sorted(x for x, s, _ in rows if s == site)
    return scores[len(scores) // 2]

offset = {site: typical(train, site) for site in "AB"}
adjust = lambda rows: [(x - offset[s], s, y) for x, s, y in rows]

fixed = fit(adjust(train))
fixed_threshold = choose(fixed, adjust(valid))
fresh = batch(4000, share_b=0.30)

show("before", report(model, threshold, fresh))
show("after", report(fixed, fixed_threshold, adjust(fresh)))
for site in "AB":
    show("warehouse " + site, report(fixed, fixed_threshold, adjust([r for r in fresh if r[1] == site])))
```

```output
before       recall  93%  precision  22%  checked  32%  cost 0.36
after        recall  91%  precision  38%  checked  18%  cost 0.24
warehouse A  recall  90%  precision  37%  checked  18%  cost 0.26
warehouse B  recall  95%  precision  39%  checked  20%  cost 0.21
```

Both sites now behave alike, and the cost falls by about a third for a slightly lower recall.

## 8. Write down the decision

A short record is part of the job:

* **Use:** flag parcels for hand checks at warehouses A and B. Not for refusing claims.
* **Known limits:** some damage is still missed; a new site or camera needs its offset measured and its results checked.
* **Watch:** the share of parcels flagged per site, weekly. It needs no labels and would have revealed this fault at once.
* **Owner:** a named person who can switch it off.

## Exercises

<details><summary>Why was the fault invisible on the validation set?</summary>
Warehouse B was only 5% of it, so its false alarms barely moved the average.
</details>

<details><summary>Why judge the fix on new data instead of the test set that revealed the fault?</summary>
The fix was designed by looking at that test set, so its score there would flatter it.
</details>

## Key terms

* **Error analysis:** examining which cases fail, to find the cause.
* **Subgroup evaluation:** measuring separately for parts of the data.
