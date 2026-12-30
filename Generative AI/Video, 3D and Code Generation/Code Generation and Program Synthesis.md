Code is text with an unforgiving judge: it can be **run**. That makes generate-and-test powerful.

**You need:** [[Constrained and Structured Generation]].

## Search and verify

The smallest version: enumerate programs until the examples pass.

```python
from itertools import product
OPS = {"+1": lambda x: x + 1, "*2": lambda x: x * 2, "square": lambda x: x * x, "-3": lambda x: x - 3}
examples = [(2, 9), (4, 25), (7, 64)]

def synthesise(max_length=3):
    for length in range(1, max_length + 1):
        for program in product(OPS, repeat=length):
            def run(x):
                for op in program:
                    x = OPS[op](x)
                return x
            if all(run(i) == o for i, o in examples):
                return program

print(synthesise())
```

```output
('+1', 'square')
```

A language model replaces blind enumeration with informed guesses.

## Sampling several times

If one attempt passes with probability p, the chance that at least one of k does (**pass@k**):

```python
for p in (0.2, 0.5):
    print(f"p = {p}: " + "  ".join(f"pass@{k} {1 - (1 - p) ** k:.2f}" for k in (1, 5, 20)))
```

```output
p = 0.2: pass@1 0.20  pass@5 0.67  pass@20 0.99
p = 0.5: pass@1 0.50  pass@5 0.97  pass@20 1.00
```

Treating attempts as independent overstates the gain somewhat.

## Passing tests is not correctness

```python
def cheat(x):
    return {2: 9, 4: 25, 7: 64}.get(x, 0)

print(all(cheat(i) == o for i, o in examples), cheat(10))
```

```output
True 0
```

Hold out tests, review the code, and run it **in a sandbox** without access to secrets or the network. Generated code can contain security flaws and invented package names.

HumanEval and pass@k come from [Chen and others (2021)](https://arxiv.org/abs/2107.03374).

## Practise

<details><summary>Why can a model that writes code well still fail in a large project?</summary>
It needs the right context: conventions, other files and intent, which tests may not capture.
</details>

## Key terms

* **pass@k:** the chance that at least one of k samples passes.
