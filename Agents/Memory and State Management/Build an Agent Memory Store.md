A small memory that writes, updates, searches, expires and saves to disk.

**You need:** [[Memory Retrieval as Agent-Time RAG]] and [[Memory Compression and Forgetting]].

## The store

```python
import json, pathlib, tempfile

class Memory:
    def __init__(self, path):
        self.path = pathlib.Path(path)
        self.items = json.loads(self.path.read_text()) if self.path.exists() else {}

    def write(self, key, text, day, pinned=False, ttl=None):
        self.items[key] = {"text": text, "day": day, "pinned": pinned, "ttl": ttl}     # same key: update, not duplicate
        self.path.write_text(json.dumps(self.items))

    def search(self, query, today, k=2):
        live = [m for m in self.items.values() if m["ttl"] is None or today - m["day"] <= m["ttl"]]
        words = set(query.lower().split())
        ranked = sorted((m for m in live if not m["pinned"]),
                        key=lambda m: (len(words & set(m["text"].lower().split())), m["day"]), reverse=True)
        return [m["text"] for m in live if m["pinned"]] + [m["text"] for m in ranked[:k]]

path = pathlib.Path(tempfile.mkdtemp()) / "memory.json"
m = Memory(path)
m.write("allergy", "allergic to peanuts", day=1, pinned=True)
m.write("city", "lives in Pune", day=2)
m.write("city", "lives in Mysuru now", day=90)                  # replaces the old city
m.write("trip", "travelling to Goa this week", day=91, ttl=7)

print(Memory(path).search("dinner in Mysuru", today=95))
print(Memory(path).search("dinner in Mysuru", today=120))
```

```output
['allergic to peanuts', 'lives in Mysuru now', 'travelling to Goa this week']
['allergic to peanuts', 'lives in Mysuru now']
```

The allergy is **always** returned, the city was **updated**, and the trip **expired**.

## Extend it

Replace word overlap with embeddings; record the source of each memory; add `forget(key)` for user requests; keep users' memories strictly separate.

## Practise

<details><summary>Why key memories by what they are about?</summary>
So a new value replaces the old instead of sitting beside it.
</details>

## Key terms

* **Time to live:** how long a memory stays valid.
