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

## Why this was surprising

Learning a task used to mean changing weights with many examples. Here two examples in the input are enough, and the change lasts only as long as the text is there.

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

## Reading the copy example

The last token seen was "Mr" followed earlier by "Dursley", so the pattern predicts "Dursley". A head doing this needs no knowledge of names: it works for any repeated sequence, including nonsense. The French–English list needs more than copying, since "cat" never appears: the mapping comes from pretraining, and the examples only say **which** mapping is wanted.

## What it depends on

Models were shown this ability at scale in GPT-3 ([Brown and others, 2020](https://arxiv.org/abs/2005.14165)). Results depend on the format, the choice and order of examples, and on the task resembling something seen in training.

## Practise

<details><summary>Does the model remember your examples tomorrow?</summary>
Not by itself. They exist only in that context, unless a product stores and re-inserts them.
</details>

## Key terms

* **Context:** the text the model currently sees.
