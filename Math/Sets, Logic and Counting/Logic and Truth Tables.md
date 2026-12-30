**Logic** combines statements that are true or false using **and**, **or**, **not**, **exclusive or** and **if … then**. A **truth table** lists every case, so there is nothing to argue about.

**You need:** [[Sets and Operations]].

## The connectives

| p | q | p and q | p or q | p xor q | if p then q |
| --- | --- | --- | --- | --- | --- |
| T | T | T | T | F | T |
| T | F | F | T | T | F |
| F | T | F | T | T | T |
| F | F | F | F | F | T |

In mathematics "or" includes both. "Exclusive or" means exactly one.

And, or, not behave like intersection, union, complement.

## A promise, not a cause

Read "if p then q" as a promise. It is broken only when the condition happens and the result does not. When it does not rain, the promise about the umbrella has not been broken, so the statement counts as true.

## The surprising column

"If p then q" is false only when p is true and q is false. "If it rains, I will take an umbrella" is broken only by a wet day without one.

It does **not** say the reverse. Two statements are easy to confuse with it:

| Statement | Same truth as "if p then q"? |
| --- | --- |
| If q then p (converse) | no |
| If not p then not q (inverse) | no |
| If not q then not p (**contrapositive**) | yes |

```python
from itertools import product

def table(f):
    return [f(p, q) for p, q in product([True, False], repeat=2)]

implies = lambda a, b: (not a) or b
original = table(implies)
print("converse:      ", table(lambda p, q: implies(q, p)) == original)
print("contrapositive:", table(lambda p, q: implies(not q, not p)) == original)
print("De Morgan:     ", table(lambda p, q: not (p and q)) == table(lambda p, q: (not p) or (not q)))
```

```output
converse:       False
contrapositive: True
De Morgan:      True
```

"All spam contains a link" says nothing about whether mail with a link is spam.

## De Morgan's laws

not (p and q) is (not p) or (not q), and not (p or q) is (not p) and (not q). Use them to simplify a tangled filter.

## Masks

Data code applies logic to whole lists at once, giving a **mask** of true and false values that selects rows.

```python
ages = [15, 34, 70, 22]
member = [True, False, True, True]
mask = [a >= 18 and m for a, m in zip(ages, member)]
print(mask, [a for a, keep in zip(ages, mask) if keep])
```

```output
[False, False, True, True] [70, 22]
```

## Practise

<details><summary>Negate "the account is new and the payment is large".</summary>
The account is not new, or the payment is not large.
</details>

<details><summary>When is "if 1 = 2 then pigs fly" true?</summary>
Always: the condition is false.
</details>

## Key terms

* **Truth table:** every combination of inputs with its result.
* **Contrapositive:** "if not q then not p", equivalent to "if p then q".
* **Mask:** a list of true and false used to select items.
