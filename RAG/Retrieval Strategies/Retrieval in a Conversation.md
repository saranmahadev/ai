"How many days of leave do I get?" — "24." — "And for new parents?" Any person understands the third line. A search engine gets three words, without a hint of leave. Most RAG systems are tested with single questions, and used in conversations. This is where they stumble first.

**You need:** [[Query Expansion and Rewriting]] and [[Multi-Turn Conversation State and Memory]].

## Say it so that a stranger would understand

Before you search, turn the last message into a question that **stands on its own**: "How many days of leave do new parents get?". A small, fast model can do this from the last few turns.

Why not simply search with the whole conversation? Because it holds everything that was talked about before:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
docs = {"annual": "Employees get 24 days of annual leave each year.", "parental": "New parents receive 26 weeks of parental leave.",
        "laptop": "Report a lost or stolen laptop to IT within 24 hours.", "expenses": "Travel expenses are paid back within 30 days."}
talk = ["My laptop was stolen, whom do I tell about the stolen laptop?", "How many days of annual leave do I get?", "And for new parents?"]
v = TfidfVectorizer(stop_words="english").fit(docs.values())
D = v.transform(docs.values())
def best(q):
    s = (D @ v.transform([q]).T).toarray().ravel()
    return sorted(((round(float(x), 2), n) for x, n in zip(s, docs)), reverse=True)[:2]
talk2 = talk[1:2] + ["I mean sick leave. And how do I report it?"]
for name, q in (("last message only", talk[2]), ("whole conversation", " ".join(talk)), ("rewritten", "How much leave do new parents get?")):
    print(f"{name:20} {best(q)}")
print("another follow-up:  ", best(talk2[1]))
```

```output
last message only    [(0.55, 'parental'), (0.0, 'laptop')]
whole conversation   [(0.48, 'laptop'), (0.29, 'parental')]
rewritten            [(0.63, 'parental'), (0.17, 'annual')]
another follow-up:   [(0.33, 'laptop'), (0.22, 'annual')]
```

The last message alone was lucky here, because it happens to contain the right word. The whole conversation drags the laptop back in, which was finished two turns ago. The rewritten question is clear.

The last line shows the more common case. "How do I report **it**?" finds the laptop, since "report" occurs there. What "it" refers to stands in no search term.

## Three decisions at each turn

1. **Is a search needed at all?** "Thanks!" needs none. Nor does "Say that more briefly". Searching anyway brings in passages that confuse the answer.
2. **Is it a new topic?** If so, don't rewrite it with the old one. "And what about parking?" isn't about parental leave. A rewriter that always mixes in the history is as bad as none.
3. **Are the passages from before enough?** "And how many weeks is that?" can be answered from what is already there.

One call can decide all three: let the model return either a question or "no search".

## Don't lose the original

Rewriting can go wrong, and then the whole answer goes wrong. So:

* search with the rewritten question **and** with the original, and merge;
* never let the rewriter **answer**. "How many of the 24 days can new parents carry over?" already contains an assumption;
* **record** both versions. When you look at a bad answer, the rewritten question is the first thing to check.

## What goes into the prompt

The history, the new passages and the question all want room ([[Context-Window Budgeting for RAG]]).

* Keep the **conversation**, shortened if it's long.
* Keep only the passages for **this** turn, and those cited in the last answers. Old passages otherwise pile up, and contradict each other.
* When the user says "no, I meant...", the correction counts, and not the first question. Say so to the rewriter.

## Test conversations

Take ten real ones, and for each turn write down the question it stands for and the passage it needs. Then measure separately: was the question rewritten rightly? Was the passage found? It's typical that the first turn scores 90% and the fourth 60%, and a test with single questions never shows it.

## Practise

<details><summary>The user writes "Are you sure?". What should be searched?</summary>
Nothing new, or the same question again to check the sources. Certainly not the words "are you sure".
</details>

<details><summary>After five turns about leave comes: "Where can I park?" The system answers about parental leave. What went wrong?</summary>
The rewriter mixed in the old topic. It has to be told that a message may begin something new.
</details>

## Key terms

* **Standalone question:** a follow-up rewritten so that it can be understood without the conversation.
* **Topic shift:** a turn that begins something new, for which the history should be left out.
