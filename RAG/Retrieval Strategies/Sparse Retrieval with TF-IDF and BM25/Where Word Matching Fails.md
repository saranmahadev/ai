Counting words goes a long way, and then it stops, always in the same places. Knowing them tells you whether your search needs a better setting or a different method.

**You need:** [[BM25]].

## Four ways to miss

```python
import re
passages = {
    "leave":  "Employees get 24 days of paid leave each year.",
    "laptop": "Lost or stolen laptops must be reported to the security desk.",
    "needed": "Approval is needed for remote work abroad.",
    "free":   "No approval is needed for remote work at home.",
}
words = lambda s: set(re.findall(r"[a-z0-9]+", s.lower())) - set("a an the is do i for of to my me".split())

def shared(question):
    hits = {n: sorted(words(question) & words(t)) for n, t in passages.items()}
    return {n: h for n, h in hits.items() if h} or "nothing"

print("holiday allowance         →", shared("holiday allowance"))
print("my laptop                 →", shared("my laptop"))
print("work with no approval     →", shared("work with no approval"))
print("is my leaving party paid  →", shared("is my leaving party paid"))
```

```output
holiday allowance         → nothing
my laptop                 → nothing
work with no approval     → {'needed': ['approval', 'work'], 'free': ['approval', 'no', 'work']}
is my leaving party paid  → {'leave': ['paid']}
```

1. **Another word for the same thing.** The handbook says "leave" and never "holiday". Nothing is found, and a person would answer at once.
2. **Another form of the word.** "Laptop" is not "laptops".
3. **The words without their meaning.** Both passages about approval match, and they say opposite things. A passage is treated as a bag of words, so the order and the "no" hardly count.
4. **The same word for another thing.** "Paid" in a question about a party finds the passage on paid leave.

The first two find too little, the last two find the wrong thing.

## What you can repair

**Word forms** are easy. Cut words down to a stem, so that "laptop" and "laptops" become one. Most search software has this as a setting for each language. It occasionally joins words it should not: a crude stemmer turns both "organ" and "organisation" into "organ". In languages that build long words out of short ones, such as German, or that write no spaces, such as Japanese, splitting words correctly matters more than any ranking formula.

**Synonyms** can be added by hand: a list saying that "holiday" also means "leave". It works well in a narrow field with its own vocabulary, and somebody has to look after the list. Instead of a list, a language model can rewrite the question in several ways ([[Query Expansion and Rewriting]]).

## What you cannot

Meaning. No list covers every way of asking. "Can I work from my mother's house in Spain?" is about remote work abroad and shares almost no word with the rule. For that you need a model that turns sentences into numbers by what they **mean**: [[Dense Retrieval]].

## Which failure do you have?

Take twenty questions that got bad answers and look at the passage that should have been found.

| What you see | What to do |
| --- | --- |
| the right passage uses other words | add search by meaning, or rewrite the question |
| a different form of the same word | turn on stemming for that language |
| it was found, but at rank 30 | re-rank the results ([[Re-Ranking Retrieved Results]]) |
| it is not in the collection | no search method will help: fix the documents |

The last row is more common than people expect.

## It fails loudly

When no words match, word search returns **nothing**, and you can tell the user so. Search by meaning always returns its nearest passages, however far away they are, and they can look plausible. A search that knows when it has failed is a real advantage, and a good reason to keep word matching as part of the system.

## Practise

<details><summary>A user types "WFH rules" and gets nothing, though the handbook covers remote work. What is the cheapest repair?</summary>
Add "WFH" as a synonym of "remote work". It is a fixed abbreviation, so a list handles it perfectly.
</details>

<details><summary>Why is stemming risky for product codes?</summary>
It may cut or merge codes that differ only at the end. Keep a second, unstemmed index for exact matches.
</details>

## Key terms

* **Vocabulary mismatch:** the question and the right passage using different words.
* **Stemming:** cutting words down to a common root form.
