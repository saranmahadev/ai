Multiply by −1, and a number jumps to the other side of zero. That is a half turn. So what should you multiply by to make a **quarter** turn? No ordinary number does it. Invent one, and call it i.

**You need:** [[Sine, Cosine and the Unit Circle]] and [[Exponents and Roots]].

## A number with two parts

A quarter turn twice is a half turn. So i × i must be −1:

$$i^2 = -1$$

Put the ordinary numbers on a line from left to right, and the multiples of i on a line going up. Every point of the plane is now a number, such as 3 + 2i: three to the right, two up. These are the **complex numbers**. The name is unlucky. They are numbers with a direction.

Adding goes part by part, like arrows. Multiplying follows the usual rules of brackets, with i² replaced by −1:

(3 + 2i)(1 + i) = 3 + 3i + 2i + 2i² = 1 + 5i

Python has them built in, and writes j for i:

```python
z = 3 + 2j
print(z * (1 + 1j), "  a quarter turn:", z * 1j, "  size:", round(abs(z), 3))
```

```output
(1+5j)   a quarter turn: (-2+3j)   size: 3.606
```

## Multiplying turns and stretches

Describe a number by its **size** (how far from zero) and its **angle**. Then multiplication becomes simple: **sizes multiply, and angles add**.

```python
import cmath, math
a, b = 2 * cmath.rect(1, math.radians(30)), 1.5 * cmath.rect(1, math.radians(45))
size, angle = cmath.polar(a * b)
print(f"size {size:.2f}, angle {math.degrees(angle):.0f} degrees")
```

```output
size 3.00, angle 75 degrees
```

2 × 1.5 = 3, and 30 + 45 = 75. So a complex number of size 1 is a pure **rotation**. This is the whole reason why we want them.

## The most useful formula

A number of size 1 at angle θ has the parts cos θ and sin θ, by the definition of sine and cosine. It can also be written as a power:

$$e^{i\theta} = \cos\theta + i \sin\theta$$

Why should a power be a rotation? Growth such as eˣ means that the change is always in the direction of the number itself. With an i in the exponent, the change is always at a **right angle** to it. And moving always at a right angle to your own position takes you round in a circle.

You can watch this happen. (1 + iθ/n)ⁿ makes n tiny steps, each at a right angle:

```python
for n in (4, 20, 1000):
    w = (1 + 1j * math.pi / 2 / n) ** n
    print(f"{n:5} steps: {w.real:.4f} + {w.imag:.4f}i")
```

```output
    4 steps: 0.0985 + 1.3286i
   20 steps: 0.0034 + 1.0634i
 1000 steps: 0.0000 + 1.0012i
```

With more and smaller steps it settles on i, which is a quarter turn.

## What it saves you

With sines and cosines, turning by one angle and then by another needs long formulas. With complex numbers it is one multiplication, because exponents add: e^(iα) · e^(iβ) = e^(i(α+β)). The formulas for cos(α + β) and sin(α + β) fall out for free, as the two parts of the result.

So wherever something turns or swings, complex numbers make the work shorter:

* **Sound and signals:** a wave is the shadow of something going round ([[Fourier Transform]]).
* **Words in order:** a popular way of telling a language model where a word stands turns pairs of numbers by an angle. It is a multiplication by e^(iθ).
* **Repeated steps:** a matrix applied again and again may turn what it is given. Then its eigenvalues are complex: the size says whether it grows, and the angle how fast it turns.

## Are they real?

You cannot have 2i apples. You cannot have −2 apples either, and people once found negative numbers just as suspicious. Numbers are tools for describing something. Negative ones describe the opposite direction, and complex ones describe turning.

## Practise

<details><summary>What is i³, and i⁴?</summary>
i³ = i² × i = −i, three quarter turns. i⁴ = 1, a full circle.
</details>

<details><summary>What are the square roots of −9?</summary>
3i and −3i, since (3i)² = 9 × (−1).
</details>

## Key terms

* **i:** the number whose square is −1. Multiplying by it is a quarter turn.
* **Complex number:** a number a + bi, seen as a point or an arrow in the plane.
* **Size and angle:** the length of that arrow, and its direction.
