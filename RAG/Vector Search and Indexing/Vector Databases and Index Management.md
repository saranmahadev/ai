An index finds neighbours. A **vector database** also has to store, update, filter, secure and recover them.

**You need:** [[Approximate Nearest Neighbor Search with HNSW]] and [[Approximate Nearest Neighbor Search with IVF and Product Quantization]].

## The operations

```python
import numpy as np

class Store:
    def __init__(self):
        self.rows = {}
    def upsert(self, key, vector, **meta):
        self.rows[key] = (np.array(vector, float) / np.linalg.norm(vector), meta)
    def delete(self, key):
        self.rows.pop(key, None)
    def search(self, vector, k=2, where=lambda meta: True):
        q = np.array(vector, float) / np.linalg.norm(vector)
        hits = [(float(v @ q), key) for key, (v, meta) in self.rows.items() if where(meta)]
        return [(key, round(s, 2)) for s, key in sorted(hits, reverse=True)[:k]]

db = Store()
db.upsert("leave-v1", [1, 0.1], year=2023)
db.upsert("laptop", [0.1, 1], year=2026)
print(db.search([1, 0]))
db.upsert("leave-v2", [1, 0.1], year=2026); db.delete("leave-v1")
print(db.search([1, 0]))
```

```output
[('leave-v1', 1.0), ('laptop', 0.1)]
[('leave-v2', 1.0), ('laptop', 0.1)]
```

## Reading the two searches

Before the update the search returns `leave-v1`; after it, `leave-v2`, and the old version is gone. That is the point of a database around the index: documents change daily. An update must remove every old chunk of the document, since a new version may have fewer chunks than the old one and leftovers would keep answering. Give chunks ids derived from their document so that they can be replaced together.

Changing the embedding model is the big operation: vectors from different models cannot be compared, so build a second index, test it, then switch.

## What else to ask

* Can it update and delete without rebuilding?
* Does filtering keep recall?
* Keyword search too, for [[Hybrid Retrieval Fusion]]?
* Access control, backups, scaling?
* Which embedding model made each vector?

An ordinary database with a vector extension, such as [pgvector](https://github.com/pgvector/pgvector) for PostgreSQL, is often enough and keeps one system to run.

## Practise

<details><summary>What must happen when a source document is deleted?</summary>
All its chunks must be removed from every index and cache.
</details>

## Key terms

* **Upsert:** insert, or replace if it already exists.
