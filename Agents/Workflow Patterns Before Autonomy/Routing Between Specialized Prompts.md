**Classify** the input, then send it to the prompt, model or process made for that kind.

**You need:** [[Prompt Chaining]].

## A router

```python
ROUTES = {"refund": ("small model", "refund policy prompt"), "bug": ("large model", "debugging prompt"),
          "other": ("small model", "general prompt")}

def classify(message):
    m = message.lower()
    if "refund" in m or "money back" in m: return "refund"
    if "error" in m or "crash" in m:       return "bug"
    return "other"

for m in ("I want my money back", "The app shows an error", "Do you ship to Leh?", "Refund me, the app crashed"):
    print(f"{classify(m):7} {ROUTES[classify(m)]}  | {m}")
```

```output
refund  ('small model', 'refund policy prompt')  | I want my money back
bug     ('large model', 'debugging prompt')  | The app shows an error
other   ('small model', 'general prompt')  | Do you ship to Leh?
refund  ('small model', 'refund policy prompt')  | Refund me, the app crashed
```

The last message has **two** intents and got one. Real routers, often a small model, need a plan for that and for uncertainty.

## Accuracy is a product

```python
router = 0.95
for handler in (0.95, 0.90):
    print(f"router {router:.0%} × handler {handler:.0%} = {router * handler:.1%} overall")
print("one general prompt, say 82% overall")
```

```output
router 95% × handler 95% = 90.2% overall
router 95% × handler 90% = 85.5% overall
one general prompt, say 82% overall
```

Routing pays only if specialist gains exceed routing errors. Measure the router on labelled examples ([[Precision, Recall and F1]]).

## Practise

<details><summary>Why include a fallback route?</summary>
So unfamiliar input is handled, or passed to a person, rather than forced into a category.
</details>

## Key terms

* **Router:** the step that chooses a path.
