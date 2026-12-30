A **linear system** asks for numbers satisfying several linear equations together, written Ax = b. There may be one solution, none or infinitely many.

**You need:** [[Equations and Solving]], [[Linear Functions]] and [[Transpose, Identity and Inverse]].

## Two pictures

**Rows:** each equation is a line, and a solution is where they all cross. **Columns:** we are asking for amounts of each column of A that combine to b.

| Lines | Columns | Solutions |
| --- | --- | --- |
| cross once | independent | exactly one |
| parallel | b outside their span | none |
| identical | b on their common line | infinitely many |

## Reading the three cases

Ask whether the two lines cross, run parallel or coincide. A computer meets all three, and nearly parallel lines, the fourth case in practice, are the dangerous one: a solution exists but is badly determined.

## Elimination

Subtract multiples of one equation from others until each has one unknown fewer, then substitute back. This is **Gaussian elimination**.

```python
import numpy as np

def solve(A, b):
    M = np.column_stack([A, b]).astype(float)
    n = len(b)
    for i in range(n):
        pivot = i + np.argmax(np.abs(M[i:, i]))     # biggest entry, for accuracy
        M[[i, pivot]] = M[[pivot, i]]
        M[i] /= M[i, i]
        for r in range(n):
            if r != i:
                M[r] -= M[r, i] * M[i]
    return M[:, -1]

A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b = [8, -11, -3]
print(np.round(solve(A, b), 6), np.round(np.linalg.solve(A, b), 6))
```

```output
[ 2.  3. -1.] [ 2.  3. -1.]
```

It costs on the order of n³ operations. Swapping in the largest pivot avoids dividing by tiny numbers.

## Sensitivity

Two nearly parallel lines cross at a point that moves a long way when one shifts slightly.

```python
A = np.array([[1, 1], [1, 1.0001]])
print(np.round(np.linalg.solve(A, [2, 2.0001]), 3))
print(np.round(np.linalg.solve(A, [2, 2.0002]), 3))
print("condition number:", round(float(np.linalg.cond(A))))
```

```output
[1. 1.]
[0. 2.]
condition number: 40002
```

A change of one part in twenty thousand in b moved the answer from (1, 1) to (0, 2). The **condition number** bounds how much relative errors can be magnified. Features that are nearly copies of each other give an ill-conditioned problem and unstable weights.

## Very large systems

With millions of unknowns, elimination is too costly, and iterative methods improve a guess step by step. Gradient descent on ‖Ax − b‖² is one.

## Practise

<details><summary>How many solutions have x + 2y = 3 and 2x + 4y = 7?</summary>
None: the left sides are proportional but the right sides are not.
</details>

## Key terms

* **Gaussian elimination:** removing unknowns one at a time.
* **Condition number:** how strongly errors in the input can be amplified.
