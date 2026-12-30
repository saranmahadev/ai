A model's weights do not change when you prompt it, yet examples in the prompt change what it does. This is **in-context learning**.

**You need:** [[Decoder-Only Architectures]].

## The prompt is just the start of a document

The model continues whatever you give it. A prompt shaped like a list of question–answer pairs makes another answer the natural continuation.

```python
examples = [("cheval", "horse"), ("chien", "dog")]
prompt = "".join(f"French: {f}\nEnglish: {e}\n\n" for f, e in examples) + "French: chat\nEnglish:"
print(prompt)
```

```output
French: cheval
English: horse

French: chien
English: dog

French: chat
English:
```

Nothing was trained. The pattern is in the context, and attention can use it.

## One mechanism: copying patterns

Some attention heads learn to find the previous occurrence of the current token and copy what followed it (**induction heads**). In miniature:

```python
def induction(tokens):
    last = tokens[-1]
    for i in range(len(tokens) - 2, -1, -1):
        if tokens[i] == last:
            return tokens[i + 1]                # what came next last time
    return None

print(induction("Mr Dursley was proud . Mr".split()))
```

```output
Dursley
```

[Olsson and others (2022)](https://arxiv.org/abs/2209.11895) linked such heads to much of in-context learning in small models. Large models do more than copy, and how much is still studied.

## What it depends on

Models were shown this ability at scale in GPT-3 ([Brown and others, 2020](https://arxiv.org/abs/2005.14165)). Results depend on the format, the choice and order of examples, and on the task resembling something seen in training.

## Practise

<details><summary>Does the model remember your examples tomorrow?</summary>
Not by itself. They exist only in that context, unless a product stores and re-inserts them.
</details>

## Key terms

* **Context:** the text the model currently sees.
