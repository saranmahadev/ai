A model in a notebook helps one person. To let an app or a website use it, put it behind an **API**: a small program that waits for requests, runs the model, and sends back the answer.

**You need:** [[Deployment and Monitoring]] and [[Testing Machine-Learning Code]].

## The conversation

The app sends a message with the inputs, and the server replies with the prediction. Both are usually written as JSON:

```text
request    POST /predict    {"area": 85, "rooms": 3}
reply      200 OK           {"price": 214.3, "model": "2026-11-04"}
```

The app need not know that there is a model, or Python. You can replace the model, and nobody notices.

## The program

[FastAPI](https://fastapi.tiangolo.com) is a common choice. This is a complete server:

```python no-run
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
model = joblib.load("house-model.joblib")                  # once, when the server starts
VERSION = "2026-11-04"

class House(BaseModel):
    area: float = Field(gt=10, lt=1000)                     # square metres
    rooms: int = Field(ge=1, le=20)

@app.post("/predict")
def predict(house: House):
    price = float(model.predict([[house.area, house.rooms]])[0])
    return {"price": round(price, 1), "model": VERSION}

@app.get("/health")
def health():
    return {"ok": True, "model": VERSION}
```

Save it as `server.py`, install with `pip install fastapi uvicorn joblib scikit-learn`, and start it:

```bash
uvicorn server:app --port 8000
```

Ask it something from another terminal:

```bash
curl -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"area": 85, "rooms": 3}'
```

Visit `localhost:8000/docs` and you find a page, made for you, on which the API can be tried out.

## Check what comes in

In training, the data was clean because you cleaned it. Requests come from the world. A model given nonsense does not complain; it returns a confident number.

That is what the `House` class is for. Let us see the same idea without the library:

```python
import math

RULES = {"area": (float, 10, 1000), "rooms": (int, 1, 20)}

def problems(request):
    found = []
    for name, (kind, low, high) in RULES.items():
        value = request.get(name)
        if value is None:
            found.append(f"{name} is missing")
        elif isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            found.append(f"{name} must be a number")
        elif not low <= value <= high:
            found.append(f"{name} = {value} is outside {low} to {high}")
    return found

for request in ({"area": 85, "rooms": 3}, {"area": 915, "rooms": 3}, {"area": 9150, "rooms": 3}, {"area": "85", "rooms": 3}, {"rooms": 3}):
    print(request, "→", problems(request) or "ok")
```

```output
{'area': 85, 'rooms': 3} → ok
{'area': 915, 'rooms': 3} → ok
{'area': 9150, 'rooms': 3} → ['area = 9150 is outside 10 to 1000']
{'area': '85', 'rooms': 3} → ['area must be a number']
{'rooms': 3} → ['area is missing']
```

The second passed, though 915 is probably square feet for an 85-metre flat. Range checks catch the absurd and not the merely wrong. So also **record** what comes in, and watch whether it still looks like the training data ([[Distribution Shift]]).

## Same preparation, both sides

The most common fault in practice: in training, areas were scaled and blanks filled one way, and the server, written by someone else, does it slightly differently. The model sees numbers it has never met, and is quietly bad.

Save the preparation **with** the model as one pipeline ([[Pipelines and Leakage]]). Then test: send ten rows from the training file through the running server and compare with the predictions you had in the notebook. They must be equal.

## Before real users

* **Load the model once,** at the start. Loading it for each request is a classic way to make a fast model slow.
* **Return the model's version** with each answer, or you cannot investigate a complaint.
* **Say no clearly.** A wrong request gets an error naming the field, not a guess.
* **Time limit and fallback.** What does the app show if the model takes ten seconds or is down?
* **Who may ask?** Require a key, and limit how often. An open API costs you money and lets others copy the model.
* **Only load files you made.** Opening a `joblib` or `pickle` file can run any code hidden in it.

## Do you need it?

If predictions are needed once a day, for a known list of customers, do not build a server. Run a script each night and write the answers into a table. It is simpler, cheaper, and cannot be down at the wrong moment.

## Practise

<details><summary>Predictions are right in the notebook and slightly off from the server. Where do you look first?</summary>
At the preparation of the inputs: scaling, the order of the columns, and how missing values are filled.
</details>

<details><summary>Why send the model's version back with every answer?</summary>
So that a strange answer can be traced to the exact model that gave it, even after it has been replaced.
</details>

## Key terms

* **API:** an agreed way for programs to ask another program for something.
* **Endpoint:** one address of an API that does one job, such as /predict.
* **Training–serving skew:** inputs prepared differently in training and in use.
