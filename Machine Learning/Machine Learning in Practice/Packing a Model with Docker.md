It runs on your laptop. The server has another version of Python and lacks a library, and it does not start. A **container** packs the program together with everything it needs, so that what you tested is what runs.

**You need:** [[Serving a Model as an API]] and [[Environments and Versions]].

*The build commands here are not run by the site's checks; the server they pack is the one from [[Serving a Model as an API]], which was.*

## More than a list of libraries

`requirements.txt` fixes the Python libraries. It does not fix Python itself, or the system libraries beneath. A container holds all of it: a small file system with an operating system's tools, Python, your libraries, your code and the model.

Two words to keep apart. An **image** is the packed box, a file. A **container** is a running copy of it. From one image you can start ten containers.

## The recipe

The instructions live in a file named `Dockerfile`:

```text
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py house-model.joblib ./

RUN useradd --create-home runner
USER runner

CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
```

Read from the top: start from a small image that has Python; work in `/app`; copy the list and install it; copy the code and the model; stop being the administrator; and say what to run.

```bash
docker build -t house-model:2026-11-04 .
```

```bash
docker run --rm -p 8000:8000 house-model:2026-11-04
```

`-p 8000:8000` connects a door of your computer to one of the container. Without it the server runs and nobody can reach it. For the same reason it must listen on `0.0.0.0`, and not only to itself.

## Why the order of lines matters

Each line makes a **layer**, and Docker keeps the finished layers. At the next build it reuses them, up to the first line whose input has changed. From there on, everything is done again.

```python
steps = [("base image", 20, "never"), ("install libraries", 180, "libraries"), ("copy code", 1, "code")]

def rebuild(order, changed):
    seconds, stale = 0, False
    for name, cost, depends in order:
        stale = stale or depends == changed
        seconds += cost if stale else 0
    return seconds

good = steps
bad = [steps[0], ("copy everything", 1, "code"), steps[1]]
for name, order in (("list first, code last", good), ("everything, then install", bad)):
    print(f"{name:25} after changing one line of code: {rebuild(order, 'code'):3} seconds")
```

```output
list first, code last     after changing one line of code:   1 seconds
everything, then install  after changing one line of code: 181 seconds
```

(Times are typical, not measured.) You change the code fifty times a day and the libraries once a month. Put what changes **rarely** at the top.

## Keep out what does not belong

`COPY . .` takes everything in the folder: the data, the `.git` history, and the file with your passwords. Anyone who gets the image can read them. Copy files by name, as above, or list the exceptions in a `.dockerignore`.

**Never put a key in an image,** not even in a line that a later line deletes: the earlier layer still holds it. Pass keys in when the container starts.

## Large models

A model of several gigabytes makes every build and start slow. Keep it outside and fetch it when the container starts, or connect a folder that holds it. Then write down exactly which version is fetched, or you have lost the certainty you came for.

For graphics cards, the driver stays on the machine and the matching libraries go into the image. Use the base images that the makers of PyTorch or NVIDIA publish.

## What a container is not

* **It is not a strong wall.** It shares the heart of the operating system with its host. For running code you do not trust, use something stronger.
* **It is not frozen for ever.** `python:3.13-slim` is a moving name: next month it is a newer build. For exact repeats, pin it by its digest. And rebuild regularly for security repairs.
* **It is not always needed.** For a script that only you run, an environment is enough. Containers pay off when the program has to run somewhere else.

## Practise

<details><summary>Every small change to the code takes three minutes to build. What is wrong with the Dockerfile?</summary>
The code is copied before the libraries are installed, so each change forces a new installation. Copy the list and install first.
</details>

<details><summary>The container runs, but localhost:8000 does not answer. Name two possible reasons.</summary>
The port was not published with -p, or the server inside listens only on 127.0.0.1 and not on 0.0.0.0.
</details>

## Key terms

* **Image:** a packed program with everything it needs to run.
* **Container:** a running copy of an image.
* **Layer:** the result of one line of a Dockerfile, reused when nothing before it changed.
