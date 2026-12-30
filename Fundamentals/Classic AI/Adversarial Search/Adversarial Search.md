In a two-player game your opponent chooses too, and chooses against you. **Minimax** handles this by assuming both sides play as well as possible: you pick the move whose worst outcome is best.

**You need:** [[Search]] and [[Kinds of Environments]].

## Why ordinary search is not enough

In a maze you control every step. In chess you control only every other one. A plan that works if the opponent cooperates is no plan, so you need an answer for every reply.

Draw the game as a tree: your moves, then their replies, then yours. Score the final positions from your point of view. Then work upwards:

* where it is **your** turn, take the **largest** value below;
* where it is **their** turn, take the **smallest**.

![A tree with three moves. Their best replies leave values 3, 2 and 2, so the first move, worth 3, is chosen.](_figures/minimax.svg)

The middle and right moves have tempting values, such as 14, but an opponent who can steer you to 2 will.

```python
tree = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]      # three moves, three replies to each
values = [min(replies) for replies in tree]     # the opponent picks the worst for us
print("value of each move:", values)
print("best move:", values.index(max(values)) + 1, "worth", max(values))
```

```output
value of each move: [3, 2, 2]
best move: 1 worth 3
```

## Reading the tree

The first move's replies are worth 3, 12 and 8, so the opponent picks 3. The second contains a tempting 14, but its worst reply is 2. Minimax ranks moves by what you can rely on, not by what you might get.

## A complete player for noughts and crosses

The game is small enough to search to the end. A win for X scores 1, a win for O scores −1, a draw 0.

```python
from functools import lru_cache

LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(board):
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]

@lru_cache(maxsize=None)
def value(board, player):
    won = winner(board)
    if won:
        return 1 if won == "X" else -1
    if "." not in board:
        return 0
    other = "O" if player == "X" else "X"
    results = [value(board[:i] + player + board[i+1:], other)
               for i, cell in enumerate(board) if cell == "."]
    return max(results) if player == "X" else min(results)

print("value of the empty board:", value("." * 9, "X"))
board = "XX.OO...."
moves = {i: value(board[:i] + "X" + board[i+1:], "O") for i, c in enumerate(board) if c == "."}
print("X to move on XX.OO....:", moves)
print("distinct positions examined:", value.cache_info().currsize)
```

```output
value of the empty board: 0
X to move on XX.OO....: {2: 1, 5: 0, 6: -1, 7: -1, 8: -1}
distinct positions examined: 5478
```

The value of the empty board is 0: with perfect play, noughts and crosses is always a draw. In the second position, square 2 (the top right) wins at once.

## When the tree is too big

Chess cannot be searched to the end. Real programs stop at some depth and score the position with an **evaluation function**, an estimate such as counting material. That is a heuristic again, and the quality of play depends heavily on it.

Two further tools make deep search possible. [[Alpha-Beta Pruning]] skips branches that cannot change the answer, without changing the result. And when chance is involved, as with dice, the tree gets chance levels whose value is the average, an approach called **expectiminimax**.

IBM's Deep Blue, which beat world champion Garry Kasparov in 1997, combined very deep search of this family with custom hardware and a carefully tuned evaluation. Later programs such as AlphaZero learned the evaluation with neural networks and chose which branches to explore with a different method, Monte Carlo tree search.

## Sources

* Murray Campbell, A. Joseph Hoane and Feng-hsiung Hsu, *Deep Blue*, Artificial Intelligence, 2002.

## Key terms

* **Minimax:** choosing the move whose value is best when the opponent replies as well as possible.
* **Game tree:** positions branching by the moves available.
* **Evaluation function:** an estimate of how good a position is.
* **Zero-sum game:** one player's gain is the other's loss.
