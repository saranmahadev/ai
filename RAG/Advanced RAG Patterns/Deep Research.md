"Which European cities have brought in a congestion charge, and what happened to traffic?" No document contains that. It needs thirty sources, contradictions have to be weighed, and the result is a report. Systems that do this work for five to thirty minutes, and return with several pages. They look like the work of a diligent assistant, and have weaknesses of their own.

**You need:** [[Agentic Retrieval]] and [[Multi-Hop and Iterative Retrieval]].

*Last reviewed January 2027.*

## A plan, a loop, a report

1. **Clarify.** Which cities, which years, how thorough? One good question back saves twenty minutes.
2. **Plan.** Split the question into parts.
3. **Search, read, note.** For each part, search and open pages. Write down **facts with their source**, and not whole pages.
4. **Look for holes.** What's still missing? What contradicts what? Go back to 3.
5. **Write.** From the notes, with a source for each statement.

The fourth step makes the difference from ordinary RAG. What you find decides what you look for next.

## Notes, and not pages

Thirty pages of 8,000 words fit into no head, and into no context either. So each page is boiled down at once to a few lines: the statement, the exact figure, the link, the date. The report is then written from these notes alone.

Often several readers work **at the same time**, one for each part of the question. That's quicker, and each keeps a clear head. But they don't know of each other. One of them has to put it together and notice when two report different figures for the same city.

## When to stop?

It could go on searching for ever. A useful sign: new sources bring nothing **new**.

```python
import numpy as np
rng = np.random.default_rng(1)
facts = 40                                               # what there is to know; some of it is mentioned everywhere, some hardly anywhere
share = np.sort(rng.beta(0.5, 1.5, facts))[::-1]
found, quiet = set(), 0
for source in range(1, 61):
    new = {i for i in range(facts) if rng.random() < share[i]} - found
    found |= new; quiet = quiet + 1 if not new else 0
    if source in (1, 3, 5, 10, 20) or quiet == 3:
        print(f"after {source:2} sources: {len(found):2} of {facts} facts   ({len(new)} new in the last one)")
    if quiet == 3:
        print("three in a row with nothing new: stop"); break
```

```output
after  1 sources: 11 of 40 facts   (11 new in the last one)
after  3 sources: 21 of 40 facts   (5 new in the last one)
after  5 sources: 23 of 40 facts   (0 new in the last one)
after  7 sources: 23 of 40 facts   (0 new in the last one)
three in a row with nothing new: stop
```

After four or five sources nothing new comes, and the rule says stop. Yet 17 of the 40 facts are still missing. They're the ones that hardly anyone mentions, and the quiet was deceptive. For those, more of the same searching helps little. You have to search **differently**, or ask someone.

Always set a limit for money and time as well.

## Typical mistakes

* **Ten sources that are one.** A press release, copied by nine newspapers. It looks like solid proof. Trace statements back to where they **began**.
* **The link doesn't say so.** The sentence is right, the source exists, but it says nothing of the kind. A second pass should open each link, and check each statement.
* **Smoothed-over disputes.** Two studies contradict each other, and the report gives an average in a calm tone. Ask for contradictions to be named.
* **What can be found isn't what there is.** Anything behind paywalls, in archives or in other languages is missing. And the report doesn't mention it.
* **It looks finished.** Headings, tables, 40 footnotes. The form of a careful study makes us read less carefully.

## How good are they?

One kind of test asks questions whose answer is hard to find and **easy to check**: a single name or year ([BrowseComp, 2025](https://arxiv.org/abs/2504.12516)). It measures persistence. Another has reports marked by people or models, point by point, for content, sources and balance ([DeepResearch Bench, 2025](https://arxiv.org/abs/2506.11763)). Results have risen quickly, and both kinds miss something: whether the **important** things are in it, and whether an expert would agree.

## Using one well

* Say what it's **for**, and how much you already know.
* Name sources that you trust, and those you don't want.
* Read the sources for the three statements on which your decision rests. Yourself.
* Use it to get an **overview** and a list of what to read. Not as the last word.

For a question with one answer, all of this is a waste. An ordinary search takes two seconds.

## Practise

<details><summary>A report gives 12 sources for a figure. How do you find out whether it's reliable?</summary>
Follow them back. If all 12 refer to one study, you have one source. Read that one.
</details>

<details><summary>Why are facts noted together with their source at once, and not at the end?</summary>
At the end, no one knows any longer where a figure came from, and a fitting link is made up or guessed.
</details>

## Key terms

* **Deep research:** a system that plans, searches many times, and writes a report with sources.
* **Saturation:** the point at which new sources bring nothing new.
* **Circular sourcing:** many sources that all go back to a single one.
