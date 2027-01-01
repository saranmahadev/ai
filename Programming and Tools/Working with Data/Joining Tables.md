Customers are in one table and orders in another. To ask "which city orders most?" you must **join** them. It is one line of code, and it can silently lose rows or count money twice.

**You need:** [[Tables with pandas]].

## Matching by a shared column

```python
import pandas as pd
customers = pd.DataFrame({"id": [1, 2, 3], "city": ["Pune", "Goa", "Pune"]})
orders = pd.DataFrame({"customer": [1, 1, 2, 9], "amount": [100, 50, 80, 70]})

for how in ("inner", "left"):
    joined = orders.merge(customers, left_on="customer", right_on="id", how=how)
    print(f"{how}: {len(joined)} rows, total {joined['amount'].sum()}")
print(joined[["customer", "amount", "city"]])
```

```output
inner: 3 rows, total 230
left: 4 rows, total 300
   customer  amount  city
0         1     100  Pune
1         1      50  Pune
2         2      80   Goa
3         9      70   NaN
```

Customer 9 is in the orders and not in the customer list. An **inner** join keeps only rows that match on both sides, so that order vanished, and 70 rupees with it. A **left** join keeps every row of the left table, and leaves a gap where nothing matched.

Start with `how="left"` from the table whose rows you are counting. Gaps can be seen. Vanished rows cannot.

`inner` is what you get if you say nothing, and that is why rows disappear so often.

## The join that doubles your money

The customer list is updated by hand, and customer 1 was entered twice:

```python
messy = pd.concat([customers, pd.DataFrame({"id": [1], "city": ["Mumbai"]})])
joined = orders.merge(messy, left_on="customer", right_on="id", how="left")
print("orders:", orders["amount"].sum(), " after joining:", joined["amount"].sum())
```

```output
orders: 300  after joining: 450
```

Nothing failed. Each of that customer's orders matched **two** rows, so each now appears twice, and sales went up by half. On a large table the total would be a few per cent too high, and nobody would ever know.

Tell pandas what you expect, and it will check:

```python
try:
    orders.merge(messy, left_on="customer", right_on="id", how="left", validate="many_to_one")
except pd.errors.MergeError as error:
    print("stopped:", str(error).split("\n")[0])
```

```output
stopped: Merge keys are not unique in right dataset; not a many-to-one merge
```

"Many to one" says: many orders may belong to one customer, and each customer appears **once** in the other table. Write it in every join. It costs nothing.

## Check every time

After a join, compare two things with what you had before:

1. **The number of rows.** For a left join on a unique column it must not change.
2. **A total you know.** Here, the sum of the amounts.

## When the names nearly match

"Pune", "pune " and "PUNE" are three different keys. So are 7 and "7". Before joining, bring both sides to the same form and type, and count what stays unmatched: `joined["city"].isna().sum()`. Look at ten of the unmatched ones by eye. They usually share one cause.

Do not join on people's names. Two people share one, and one person spells it two ways. Use an identifier.

## Time makes it harder

Joining today's customer details to last year's orders gives each old order the **current** city, which may not be where the customer lived then. For a model this is worse than untidy: it lets information from the future slip into the past. Keep the date of each change and join what was true at the time.

## Practise

<details><summary>You left-join 10,000 orders with a product table and get 10,240 rows. What happened?</summary>
Some products appear more than once in the product table, so their orders were repeated.
</details>

<details><summary>Your sales total falls by 3% after adding customer data. What do you suspect?</summary>
An inner join dropped the orders whose customer is missing. Use a left join and look at which are unmatched.
</details>

## Key terms

* **Join (merge):** combining rows of two tables that share a key.
* **Left join:** keeping every row of the first table, matched or not.
* **Key:** the column that says which rows belong together.
