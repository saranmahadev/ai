Many requests begin with the same text: a system prompt, a long document, the earlier conversation. Its keys and values can be computed once and **reused**.

**You need:** [[KV-Caching for Autoregressive Inference]] and [[Multi-Turn Conversation State and Memory]].

## Why a prefix and not any overlap

The stored keys and values of token 100 were computed from tokens 1 to 100. If any earlier token differs, they describe a different text and cannot be used, even though token 100 itself is the same.

## Only an identical prefix

```python
def reusable(cached, new):
    n = 0
    while n < min(len(cached), len(new)) and cached[n] == new[n]:
        n += 1
    return n

system = "You are a helpful assistant . Answer briefly .".split()
document = ("clause " * 5000).split()
cached = system + document + "What is the fee ?".split()

good = system + document + "When does it end ?".split()
bad = ["Date:", "Tuesday"] + system + document + "When does it end ?".split()
for name, request in (("same prefix", good), ("date added at the top", bad)):
    print(f"{name:22} reuses {reusable(cached, request):5} of {len(request)} tokens")
```

```output
same prefix            reuses  5009 of 5014 tokens
date added at the top  reuses     0 of 5016 tokens
```

One changed token invalidates everything after it, because each position's state depends on all before it.

```bench
id: kv-cache-session-reuse
title: Reuse the prefix
fallback: Change how much of a request matches the cache and see the work saved.
```

## Reading the two cases

With the same instructions first, 5,009 of 5,014 tokens are reused and only the new question is processed. Adding a date at the top reuses nothing: one small change at the start costs the whole prompt again. Caches are also usually kept only for a limited time, and must not be shared between users who should not see each other's text.

## Arrange prompts for it

Put **stable** text first (instructions, documents) and **changing** text last (time, user details, the question). Providers often charge less for cached input tokens.

## Practise

<details><summary>Why is a cache not a memory?</summary>
It only saves recomputation of text that is sent again; it adds no information.
</details>

## Key terms

* **Prefix caching:** reusing computation for an identical beginning.
