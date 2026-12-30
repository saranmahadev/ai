Assume the agent will sometimes do the wrong thing, and limit what it **can** reach.

**You need:** [[Code-Execution Agents]].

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

## Real isolation

A container or virtual machine with: only the needed files, **no secrets**, network off or limited to an allow list, CPU, memory and time limits, and throwaway state. Prefer the isolation your platform provides to your own string checks.

## Practise

<details><summary>Why restrict the network?</summary>
So a mistaken or tricked agent cannot send data away or fetch harmful code.
</details>

## Key terms

* **Blast radius:** how much can be damaged if something goes wrong.
