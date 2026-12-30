The same sentence costs different numbers of tokens in different languages, so some users pay more and fit less into the context.

**You need:** [[Byte Pair Encoding]] and [[Data Mixture and Domain Weighting]].

## Why scripts differ

Text is stored as bytes. In UTF-8, basic Latin letters take 1 byte each, Greek letters 2 and Devanagari and Japanese characters 3. A byte-level tokenizer builds longer tokens only by merging sequences it saw often, so the heavily represented language ends up with whole words as single tokens and others stay near one token per byte or character.

## Bytes before any merges

```python
sentences = {"English": "Where is the station?", "French": "Où est la gare ?",
             "Greek": "Πού είναι ο σταθμός;", "Hindi": "स्टेशन कहाँ है?", "Japanese": "駅はどこですか？"}
for language, s in sentences.items():
    print(f"{language:9} {len(s):2} characters {len(s.encode('utf-8')):3} bytes")
```

```output
English   21 characters  21 bytes
French    16 characters  17 bytes
Greek     20 characters  36 bytes
Hindi     15 characters  39 bytes
Japanese   8 characters  24 bytes
```

A byte-level tokenizer starts from these lengths and shortens them only where its training text contained the language often enough to learn merges. Languages with little data stay long.

## The effect

Studies of commercial tokenizers found some languages needing many times more tokens than English for the same content ([Petrov and others, 2023](https://arxiv.org/abs/2305.15425); [Ahia and others, 2023](https://arxiv.org/abs/2305.13707)). That means higher price, slower replies and less context, and usually lower quality too.

## Reading the table

The Hindi phrase is shorter than the English one in characters (15 against 21) and nearly twice as long in bytes (39 against 21). These are starting lengths, not final token counts: merges shrink all of them, by different amounts. To compare languages fairly, tokenize **the same content** in each with the tokenizer you will use.

## Remedies

Balance the text used to train the tokenizer, enlarge the vocabulary, and evaluate **per language** rather than on an average.

## Practise

<details><summary>Why is an average accuracy misleading here?</summary>
It is dominated by the languages with most test data and can hide very poor results in others.
</details>

## Key terms

* **Fertility:** the number of tokens per word.
