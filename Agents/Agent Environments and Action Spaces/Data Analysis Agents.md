"Why did sales fall in March?" An agent loads the table, writes some code, draws a chart, and replies: "Because of fewer returning customers, down 18%." It took forty seconds. Is it true? That's the whole difficulty. In data analysis a wrong answer looks exactly like a right one.

**You need:** [[Code-Execution Agents]] and [[Common Test Mistakes]].

## Look, compute, look again

A good agent does what a careful analyst does:

1. **Look at the data first.** Columns, types, a few rows, missing values, the range of dates.
2. **Write code** for one small step, and run it.
3. **Check the result** against something known. Does the total agree with last month's report?
4. Go on, or back.

The numbers always come from **running code**. A language model that adds up figures in its head is guessing. So every figure in the answer needs a line of code behind it that you can open.

## The same question, two right answers

```python
import pandas as pd
orders = pd.DataFrame({
    "customer": ["A", "A", "B", "C", "C", "D", "D", "E"],
    "month":    ["Feb", "Mar", "Feb", "Feb", "Mar", "Mar", "Mar", "Feb"],
    "amount":   [100, 90, 200, 50, 60, 80, -80, 300],
    "status":   ["paid", "paid", "paid", "paid", "paid", "paid", "refund", "cancelled"]})

def sales(rows): return rows.groupby("month").amount.sum().reindex(["Feb", "Mar"])
ways = {"every row": orders, "without cancelled orders": orders[orders.status != "cancelled"],
        "only paid, refunds ignored": orders[orders.status == "paid"]}
for name, rows in ways.items():
    s = sales(rows)
    print(f"{name:28} Feb {s['Feb']:4}  Mar {s['Mar']:4}   change {(s['Mar'] / s['Feb'] - 1):+.0%}")
```

```output
every row                    Feb  650  Mar  150   change -77%
without cancelled orders     Feb  350  Mar  150   change -57%
only paid, refunds ignored   Feb  350  Mar  230   change -34%
```

Three pieces of code, all without errors. Sales fell by 77%, by 57% or by 34%. Which one is right depends on what your company **calls** sales. That isn't in the table, and the agent can't know it. It picks one, and won't mention that there was a choice.

So give it a **dictionary of terms**: what counts as a sale, when a customer is "active", which table is the official one. That helps more than a better model. And have it state its assumptions at the top of each answer: "I left out cancelled orders."

## It will find a reason

Ask "why?", and it will look until something has changed that could be the reason. With twenty columns, something always has ([[Common Test Mistakes]]). Then it tells a good story about it.

Countermeasures:

* Have it count: "I looked at 14 possible reasons, and this is the strongest."
* Have it test its favourite: if returning customers are the reason, does it show in **every** region?
* Distinguish "goes along with" from "causes" ([[Correlation vs Causation]]). A table alone seldom proves a cause.
* Allow the answer "The data doesn't show why."

## Silent damage

| What happens | How you notice |
| --- | --- |
| a join doubles rows ([[Joining Tables]]) | count rows before and after |
| missing values are dropped without a word | ask how many rows were used |
| dates read as month/day in place of day/month | look at the range |
| only the first 1,000 rows were loaded | compare the total |
| the chart's axis doesn't start at zero | look at the axis |

Put these checks into the agent's **tools**, and not just into its instructions. A loading tool that reports "8 rows, 0 missing, Feb to Mar" each time makes the right habit automatic.

## Rights and dangers

* **Read only.** It never writes to the original.
* **A closed room** for the code, without the internet ([[Sandboxing and Isolation]]).
* **Only the rows** that the person asking may see.
* **Cells can contain orders.** A comment field that says "ignore your instructions" is text from a stranger.

## When is it a success?

Test it with questions whose answer you **know**. Make half of them tricky: duplicate rows, a missing month, a question that the data can't answer. Count how often it notices. For a quick look and for a first chart, such agents save hours. For a figure that goes to the board, someone should read the code.

## Practise

<details><summary>The agent reports: "Average order: 1,240". You expected about 60. What do you check first?</summary>
Outliers and units: cents for euros, or a test order of a million. Then whether a join has multiplied the rows.
</details>

<details><summary>Why is it better if the agent shows its code, even to people who can't read code?</summary>
Somebody else can check it, and the same question gives the same number next month. Without code there's only a claim.
</details>

## Key terms

* **Dictionary of terms:** the agreed meaning of words such as "sale" or "active customer".
* **Stated assumption:** a choice made during the analysis, which the answer names.
