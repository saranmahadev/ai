Assume the agent will sometimes do the wrong thing, and limit what it **can** reach.

**You need:** [[Code-Execution Agents]].

## Why isolate

Instructions shape what an agent **tends** to do. Isolation fixes what it **can** do, whatever it tends to do, including when it is mistaken, tricked by text it read, or running code it wrote a moment ago and nobody reviewed.

## Confine paths properly

```python
from pathlib import Path
ROOT = Path("/work/project").resolve()
def allowed(requested):
    target = (ROOT / requested).resolve()
    return target == ROOT or ROOT in target.parents

for p in ("notes.txt", "src/app.py", "../secrets.env", "/etc/passwd", "src/../../x"):
    print(f"{p:15} {allowed(p)}")
```

```output
notes.txt       True
src/app.py      True
../secrets.env  False
/etc/passwd     False
src/../../x     False
```

Checking that the text *starts with* the folder name would let `..` escape. Even this is one layer, not a sandbox.

## Reading the checks

`resolve()` turns each request into a full path, following `..` and symbolic links, before the test. That is why `src/../../x` is refused although it begins innocently. An absolute path such as `/etc/passwd` replaces the root when joined, and the check catches that too.

It still has gaps: a link could be changed between the check and the use, and code run by the agent does not call your function at all. Path checks protect your own tools; only the operating system's isolation confines arbitrary code.

## Real isolation

A container or virtual machine with: only the needed files, **no secrets**, network off or limited to an allow list, CPU, memory and time limits, and throwaway state. Prefer the isolation your platform provides to your own string checks.

## Practise

<details><summary>Why restrict the network?</summary>
So a mistaken or tricked agent cannot send data away or fetch harmful code.
</details>

## Key terms

* **Blast radius:** how much can be damaged if something goes wrong.
