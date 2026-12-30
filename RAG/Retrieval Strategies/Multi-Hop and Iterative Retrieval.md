Some questions need one fact to find the next: "What is the meal limit in the city where Asha works?"

**You need:** [[Anatomy of a RAG Pipeline]].

## Two searches, chained

```python
facts = ["Asha works in the Pune office.", "The meal limit in Pune is 1500 rupees.", "Ravi works in the Mumbai office."]

def search(*words):
    return max(facts, key=lambda f: sum(w.lower() in f.lower() for w in words))

first = search("Asha", "works")
city = first.split(" in the ")[1].split()[0]
second = search("meal limit", city)
print("hop 1:", first)
print("hop 2:", second)
```

```output
hop 1: Asha works in the Pune office.
hop 2: The meal limit in Pune is 1500 rupees.
```

The second query **could not be written** before the first result came back.

```bench
id: multi-hop-retrieval
title: One hop leads to the next
fallback: Step through a question that needs two retrievals.
```

In real systems a model writes each follow-up query, decides whether it has enough, and stops at a step limit ([[Self-RAG and Reflective Retrieval]]). [HotpotQA](https://arxiv.org/abs/1809.09600) is a standard test.

## The cost

Several searches and model calls, and an early wrong hop misleads every later one.

## Practise

<details><summary>Could retrieving more chunks in one search answer this?</summary>
Sometimes by luck; but nothing in the question mentions Pune, so the second fact is unlikely to rank highly.
</details>

## Key terms

* **Hop:** one retrieval step in a chain.
