A **function** is a rule that gives exactly one output for each input. An image goes in and a label comes out; a sentence goes in and probabilities for the next word come out. A model is a function with adjustable numbers.

**You need:** [[Variables and Expressions]].

## One input, one output

f(x) = 2x + 1 is read "f of x". f(3) means put 3 wherever x appears, giving 7. The same input always gives the same output. Two inputs may share an output: for f(x) = x², both 2 and −2 give 4. One input may never give two.

In a graph, that means every vertical line crosses at most once.

## The vending machine

Press a button, get a drink. The same button must always give the same drink, though two buttons may give the same one. A button that gave different drinks at random would not be a function.

## Domain and range

The **domain** is the inputs allowed; the **range** is the outputs that occur. √x needs x ≥ 0. 1/x excludes 0. x² − 4 takes any number and never goes below −4.

f: A → B says "f takes things from A to things in B", and A and B need not be numbers.

## Functions of many things

A model usually takes a whole list of numbers, and often returns one. f: ℝⁿ → ℝᵐ means n numbers in, m numbers out.

```python
def classify(pixels):                      # many numbers in, two numbers out
    brightness = sum(pixels) / len(pixels)
    return {"bright": brightness, "dark": round(1 - brightness, 2)}

print(classify([0.9, 0.8, 0.7, 1.0]))
```

```output
{'bright': 0.85, 'dark': 0.15}
```

## A family of functions

f(x; w, b) = wx + b is one function for each choice of w and b: a **family**. The semicolon separates inputs from parameters. Choosing a model means choosing the family, and training means choosing a member.

Functions can also be passed around like values, which is how code builds a family:

```python
def line(w, b):
    return lambda x: w * x + b

steep, flat = line(3, 0), line(0.5, 2)
print(steep(4), flat(4))
```

```output
12 4.0
```

## A function need not be a formula

A table, a program or a trained network all qualify. What matters is one output per input. (A language model that samples randomly is a function from text to **probabilities**; the random choice comes afterwards.)

## Practise

<details><summary>What is the domain of 1/(x − 2)?</summary>
All numbers except 2.
</details>

<details><summary>Is "a person → their phone numbers" a function?</summary>
Not to single numbers, since one person may have two. It is a function to the set of their numbers.
</details>

## Key terms

* **Domain:** allowed inputs.
* **Range:** outputs that occur.
* **Parameterised function:** a family indexed by parameters.
