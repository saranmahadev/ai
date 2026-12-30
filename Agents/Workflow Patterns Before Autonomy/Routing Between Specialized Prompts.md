**Classify** the input, then send it to the prompt, model or process made for that kind.

**You need:** [[Prompt Chaining]].

## Why route at all

A prompt tuned for refund requests tends to get worse at debugging questions when you add debugging instructions to it, and the reverse. Separate routes let each be improved and tested on its own. Routing also lets cheap, common requests go to a small model and hard ones to a large model.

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

## Choosing the classifier

Keyword rules, as above, are free and predictable but miss paraphrases ("I was charged twice and want it returned" contains neither phrase). A small model or a trained classifier handles wording better. Either way, give it an honest way to say **unsure**, and send those cases to a general prompt or a person.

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

## What the numbers mean

With a 95% router and 95% handlers the system gets 90.2%, clearly above the 82% of one general prompt. With 90% handlers the gain shrinks to 85.5%. The calculation assumes a misrouted request always fails; if other handlers can still cope, the real figure is higher. Measure the router and each handler separately, or you will not know which to fix.

## Practise

<details><summary>Why include a fallback route?</summary>
So unfamiliar input is handled, or passed to a person, rather than forced into a category.
</details>

## Key terms

* **Router:** the step that chooses a path.
