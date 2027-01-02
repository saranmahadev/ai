Two shops stand on the same street. If both keep prices up, both do well. If one cuts its prices, it takes the other's customers. What should each do? It depends on what the other does, and the other is thinking the same. **Game theory** is about choices like this.

**You need:** [[Adversarial Search]] and [[Goals, Utility and Rationality]].

## Not every opponent is an enemy

In chess, whatever you gain, the other side loses. Most of life isn't like that. Shops, drivers at a junction and countries can **both** gain, or both lose. And they often choose at the same moment, without seeing the other's move.

Write down what each gets for every pair of choices:

| | B keeps prices | B cuts |
| --- | --- | --- |
| **A keeps prices** | A 10, B 10 | A 2, B 14 |
| **A cuts** | A 14, B 2 | A 5, B 5 |

Put yourself in A's place. If B keeps prices, cutting gives you 14 and not 10. If B cuts, cutting gives you 5 and not 2. So cutting is better **whatever B does**. B reasons the same way. Both cut, and both get 5, although 10 each was on offer.

This is the **prisoner's dilemma**. Two sensible choices add up to a foolish result.

## Where no one wants to move

A pair of choices is a **Nash equilibrium** when neither side would gain by changing **alone**. It is where things tend to come to rest.

```python
def equilibria(game):
    """game[i][j] = (what A gets, what B gets)"""
    rows, cols = range(len(game)), range(len(game[0]))
    return [(i, j) for i in rows for j in cols
            if game[i][j][0] == max(game[k][j][0] for k in rows)
            and game[i][j][1] == max(game[i][k][1] for k in cols)]

prices = [[(10, 10), (2, 14)], [(14, 2), (5, 5)]]
which_side = [[(5, 5), (0, 0)], [(0, 0), (5, 5)]]         # drive on the left or on the right
penalty = [[(-1, 1), (1, -1)], [(1, -1), (-1, 1)]]        # goalkeeper and striker, left or right
for name, game in (("prices", prices), ("which side to drive", which_side), ("penalty kick", penalty)):
    print(f"{name:20} {equilibria(game)}")
```

```output
prices               [(1, 1)]
which side to drive  [(0, 0), (1, 1)]
penalty kick         []
```

Three games, three pictures:

* **Prices:** one resting point, and it is bad for both. The word *equilibrium* means stable. It does not mean good.
* **Driving:** two, and both are fine. What matters is that all choose the **same** one. That is what rules and habits are for.
* **Penalties:** none. Whoever is predictable loses.

## Be unpredictable on purpose

The goalkeeper's answer is to choose at random, with the right chances. Then there is always an equilibrium. John Nash proved it for every game with a limited number of choices ([1950](https://doi.org/10.1073/pnas.36.1.48)).

What are the right chances? Those at which the other side has nothing to gain by leaning either way. Suppose the striker scores more surely on his right:

```python
# chance of a goal: (kick, dive)
goal = {("L", "L"): 0.5, ("L", "R"): 0.9, ("R", "L"): 0.95, ("R", "R"): 0.7}
def best_kick(dive_left):
    return max(dive_left * goal[k, "L"] + (1 - dive_left) * goal[k, "R"] for k in "LR")

q = min((i / 1000 for i in range(1001)), key=best_kick)
print(f"dive left {q:.0%} of the time: goals {best_kick(q):.1%}")
print(f"dive left half the time:  goals {best_kick(0.5):.1%}")
```

```output
dive left 31% of the time: goals 77.7%
dive left half the time:  goals 82.5%
```

Diving half and half isn't best. The goalkeeper should go more often to the right, where the striker is stronger, until both sides are equally good for the striker.

## Changing the game

If the resting point is bad, clever players won't save you. **Change the payoffs.** A fine, a contract, a reputation, or simply meeting again tomorrow can make keeping your word the better choice. Designing rules so that selfish choices lead to good results is a field of its own, called **mechanism design**. Auctions for adverts work on it.

## Where AI meets this

* Programs that play poker look for strategies close to an equilibrium, since they cannot be exploited.
* Two networks that train against each other are playing such a game. One way of making pictures works like this, and belongs to the [[Deep Learning]] course.
* Agents that trade, bid or share a road must expect the others to adapt. A rule that works well while you are the only one using it may fail as soon as everybody does.

## Where it misleads

The theory assumes that all sides know the payoffs and reason without mistakes. People don't. They punish unfairness at their own cost, trust strangers and make errors. An equilibrium tells you what is stable among perfect reasoners, and it is a starting point for guessing what people will do, not a forecast.

## Practise

<details><summary>Two firms can each develop a dangerous technology quickly or carefully. Careful is best for both, but being slower than the other is worst. What kind of game is this?</summary>
A prisoner's dilemma, if rushing is better whatever the other does. Agreements that can be checked change the payoffs.
</details>

<details><summary>Can a game have an equilibrium that both players would like to leave?</summary>
Yes: the price war. Neither can leave it alone without losing.
</details>

## Key terms

* **Payoff:** what a player gets from a combination of choices.
* **Nash equilibrium:** choices from which no one gains by changing alone.
* **Mixed strategy:** choosing at random, with chosen probabilities.
