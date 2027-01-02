A chess position has about 30 moves, each with 30 replies, and so on. You cannot look at everything. **Monte Carlo tree search** looks at a little of everything at first, and then spends its time where it is most promising.

**You need:** [[Adversarial Search]], [[Bandits and Exploration]] and [[Learning from Complete Episodes]].

## Two ideas joined

* To judge a position without knowing anything about the game, **play it out at random** many times and see who wins. A poor guess each time, and a useful one on average.
* Choosing which move to examine next is a **bandit** problem. Try the one that looks best, but give the rarely tried ones a chance.

Put them together, at every position in the tree. One round has four parts:

1. **Go down** the tree, at each position choosing by "results so far, plus a bonus for being little visited";
2. **add** one new position at the bottom;
3. **play on at random** from there to the end;
4. **carry the result back** to every position on the way, switching sides at each step, since my win is your loss.

![The four steps in a ring: select, expand, play out, back up, and round again.](_figures/mcts.svg)

Repeat as long as you have time, and then play the move that was visited **most**.

## Learning noughts and crosses from nothing

The program knows the rules and no strategy at all. Its opponent is **perfect**, so a draw is the best that can be had.

```python
import math, random
from functools import lru_cache
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def winner(b):
    return next((b[i] for i, j, k in LINES if b[i] and b[i] == b[j] == b[k]), 0)

def moves(b):          return [m for m in range(9) if b[m] == 0]
def play(b, m, side):  return b[:m] + (side,) + b[m + 1:]

def search(board, side, rounds, r):
    visits, total = {}, {}

    def one_round(b, side):                                    # returns the result for `side`
        if winner(b):   return -1.0                            # the other side has just won
        if not moves(b): return 0.0
        if b not in visits:                                    # a new position: play on at random
            visits[b], total[b] = dict.fromkeys(moves(b), 0), dict.fromkeys(moves(b), 0.0)
            end, turn = b, side
            while not winner(end) and moves(end):
                end, turn = play(end, r.choice(moves(end)), turn), -turn
            return float(winner(end) * side)
        n, w, all_visits = visits[b], total[b], sum(visits[b].values())
        m = max(n, key=lambda m: math.inf if n[m] == 0 else w[m] / n[m] + 1.4 * math.sqrt(math.log(all_visits + 1) / n[m]))
        result = -one_round(play(b, m, side), -side)
        n[m] += 1; w[m] += result
        return result

    for _ in range(rounds):
        one_round(board, side)
    return max(visits[board], key=visits[board].get), visits[board]

@lru_cache(None)
def perfect(b, side):                                          # the true value, by complete search
    if winner(b):   return -1
    if not moves(b): return 0
    return max(-perfect(play(b, m, side), -side) for m in moves(b))

for rounds in (5, 20, 100, 400):
    r, lost = random.Random(0), 0
    for game in range(40):
        b, side, me = (0,) * 9, 1, 1 if game % 2 else -1
        while not winner(b) and moves(b):
            if side == me:
                m, _ = search(b, side, rounds, r)
            else:
                m = r.choice([m for m in moves(b) if -perfect(play(b, m, side), -side) == perfect(b, side)])
            b, side = play(b, m, side), -side
        lost += winner(b) == -me
    print(f"{rounds:3} rounds of thought per move: lost {lost:2} of 40 games against a perfect player")
```

```output
  5 rounds of thought per move: lost 40 of 40 games against a perfect player
 20 rounds of thought per move: lost 28 of 40 games against a perfect player
100 rounds of thought per move: lost 10 of 40 games against a perfect player
400 rounds of thought per move: lost  3 of 40 games against a perfect player
```

Nobody taught it to block a line of two. It found out, because lines that do not block end badly in the random play-outs.

## Where the time goes

Give it a position in which it can win at once, with crosses on 0 and 1 and square 2 free:

```python
board = (1, 1, 0, -1, -1, 0, 0, 0, 0)
move, visits = search(board, 1, 200, random.Random(0))
print("plays", move, " visits per move:", visits)
```

```output
plays 2  visits per move: {2: 177, 5: 10, 6: 5, 7: 3, 8: 4}
```

It gave nearly nine tenths of its thinking to the winning move, and only glances to the others. That is the gain over searching everything to the same depth. The attention follows the promise.

## Strengths and weaknesses

* **It can stop at any time** and give its best move so far.
* It needs only the **rules**, with no expert knowledge.
* It copes with many possible moves. Computer Go was weak for decades, and this method, from [2006](https://doi.org/10.1007/11871842_29), was its first great step.
* **It misses traps.** If one exact reply out of thirty refutes a move, random play hardly ever finds it, and the move looks good for a long time.
* **Random play-outs can be silly.** In many games they say little about good play. The cure is to replace them with a network's opinion, which is the next lesson.
* It needs a model you can **step forward and rewind**. For games, the rules are one. For the real world, you have to build or learn it.

It is used beyond games, for planning routes, chemical syntheses, and the steps of a proof.

## Practise

<details><summary>Why play the most visited move at the end, and not the one with the best average?</summary>
A move visited three times may have a fine average by luck. Many visits mean that it stayed good on closer inspection.
</details>

<details><summary>What would happen with the exploration bonus set to zero?</summary>
The search would stick with the first move that gave a good result, and might never look at a better one.
</details>

## Key terms

* **Play-out:** finishing a game with quick, often random, moves to get a result.
* **UCT:** choosing by average result plus a bonus for few visits, at each position of the tree.
