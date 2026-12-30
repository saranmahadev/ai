**Alpha-beta pruning** gets exactly the same answer as minimax while examining far fewer positions. The moment a branch is proven worse than an option already available, the rest of it is skipped.

**You need:** [[Adversarial Search]].

## The key observation

Take the tree from [[Adversarial Search]]. The first move is worth 3. Now look at the second move, and suppose its first reply is 2. The opponent can force 2 or less there. You already have 3. Whatever the other replies are, you will never choose this move, so there is no need to look at them.

The search carries two bounds down the tree:

* **alpha:** the best value you can already guarantee;
* **beta:** the best (lowest) the opponent can already guarantee.

When `alpha ≥ beta`, the current branch cannot matter.

```python
def alphabeta(node, maximising, alpha, beta, seen):
    if isinstance(node, int):
        seen.append(node)
        return node
    best = -10**9 if maximising else 10**9
    for child in node:
        v = alphabeta(child, not maximising, alpha, beta, seen)
        if maximising:
            best, alpha = max(best, v), max(alpha, v)
        else:
            best, beta = min(best, v), min(beta, v)
        if alpha >= beta:
            break                      # nothing further here can change the result
    return best

seen = []
result = alphabeta([[3, 12, 8], [2, 4, 6], [14, 5, 2]], True, -10**9, 10**9, seen)
print("value", result, "after looking at", len(seen), "of 9 leaves:", seen)
```

```output
value 3 after looking at 7 of 9 leaves: [3, 12, 8, 2, 14, 5, 2]
```

The leaves 4 and 6 were never examined.

## Why nothing is lost

A skipped leaf could only make a branch worse for the opponent's chooser or better for it, never enough to change what you would pick. In the second branch, a reply of 2 already loses to your 3; further replies can only lower what the opponent concedes.

## How much it saves

```python
LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
count = 0

def search(board, player, alpha, beta, prune):
    global count
    count += 1
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return 1 if board[a] == "X" else -1
    if "." not in board:
        return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if board[i] != ".":
            continue
        v = search(board[:i] + player + board[i+1:], "O" if player == "X" else "X", alpha, beta, prune)
        if player == "X":
            best, alpha = max(best, v), max(alpha, v)
        else:
            best, beta = min(best, v), min(beta, v)
        if prune and alpha >= beta:
            break
    return best

for prune in (False, True):
    count = 0
    result = search("." * 9, "X", -2, 2, prune)
    print(f"{'alpha-beta' if prune else 'minimax   '}: value {result}, {count:,} positions visited")
```

```output
minimax   : value 0, 549,946 positions visited
alpha-beta: value 0, 18,297 positions visited
```

## Order matters

Pruning works best when the strongest moves are tried first, because strong bounds cut more. With ideal ordering, alpha-beta examines about the square root of the number of leaves that minimax does, which lets it search roughly twice as deep in the same time. Programs therefore guess good moves first, for example captures in chess, or the best move from a shallower search. Donald Knuth and Ronald Moore analysed the algorithm in 1975.

## Quick check

<details><summary>Can alpha-beta ever choose a different value from minimax?</summary>
No. It only skips branches that provably cannot affect the result.
</details>

## Sources

* Donald Knuth and Ronald Moore, *An analysis of alpha-beta pruning*, Artificial Intelligence, 1975.

## Key terms

* **Pruning:** not exploring a branch that cannot change the answer.
* **Move ordering:** trying promising moves first so that more can be pruned.
