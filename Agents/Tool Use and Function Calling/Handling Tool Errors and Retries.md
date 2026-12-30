Tools fail: timeouts, bad arguments, limits. What the agent does next decides whether it recovers or spins.

**You need:** [[Re-Planning on Failure]].

## Two kinds of failure

A **transient** failure, such as a timeout, a rate limit or a brief outage, may not happen again. If each try succeeds with probability p independently, the chance that n tries all fail is (1 − p)ⁿ: at p = 0.7, four tries succeed 99.19% of the time. A **permanent** failure, such as a malformed argument or a missing permission, has p = 0 for that call, and no number of retries changes it. Classify the error before deciding.

## Retry only what can succeed

```python
def call_with_retry(tool, attempts=4):
    wait = 1
    for attempt in range(1, attempts + 1):
        status = tool(attempt)
        if status == "ok":
            return f"ok on attempt {attempt}"
        if status in ("bad request", "not allowed"):
            return f"give up at once: {status}"           # retrying the same call cannot help
        print(f"  attempt {attempt}: {status}, wait {wait}s")
        wait *= 2                                         # exponential backoff
    return "gave up: tell the model and the user"

print(call_with_retry(lambda n: "ok" if n == 3 else "timeout"))
print(call_with_retry(lambda n: "bad request"))
```

```output
  attempt 1: timeout, wait 1s
  attempt 2: timeout, wait 2s
ok on attempt 3
give up at once: bad request
```

Add random **jitter** so many agents do not retry together.

## Reading the run

The waits double: 1 s, 2 s, then 4 s. A struggling service gets more room each time instead of a burst of repeats. The second call stops at once, because "bad request" will not improve. The independence assumed above often fails in practice (during an outage every try fails together), so cap both the number of attempts and the total time.

For an agent there is a third option besides retrying and giving up: **change the call**. A clear error message lets the model correct an argument or pick another tool, which a plain retry never does.

## Retrying can repeat an action

A timeout does not mean nothing happened:

```python
charged, seen = [], set()
def charge(amount, key=None):
    if key in seen:
        return "already done"
    seen.add(key); charged.append(amount)
    return "charged"

charge(500); charge(500)                                  # no key: charged twice
charge(900, key="order-17"); charge(900, key="order-17")  # same key: once
print(charged)
```

```output
[500, 900]
```

An **idempotency key** makes repeating safe.

```bench
id: tool-retry-success
title: Retry until it works
fallback: Step through repeated attempts and see the chance of success rise.
```

## Practise

<details><summary>What should the error message given to the model say?</summary>
What went wrong and what would be valid, so the next call can be different.
</details>

## Key terms

* **Idempotent:** doing it twice has the same effect as doing it once.
