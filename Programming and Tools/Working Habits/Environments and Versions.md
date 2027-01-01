Your code depends on other people's code, and theirs changes. An **environment** is a private set of libraries for one project, with their versions written down, so that it runs the same next year and on someone else's machine.

**You need:** [[Names and Values]].

## Two projects, one computer

Project A needs version 1 of a library. Project B needs version 2. Install for B, and A breaks, although nobody touched it. So give each project its own:

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install numpy pandas scikit-learn
```

The first line makes a folder `.venv` with its own Python. The second switches your terminal to it (on Windows, `.venv\Scripts\activate`). After that, `pip` installs into this project only. If it goes wrong, delete the folder and start again. Nothing else is affected, and that alone is reason enough.

## Write down what you used

```bash
pip freeze > requirements.txt
```

This lists each library with its exact version. Anyone can then rebuild the same set:

```bash
pip install -r requirements.txt
```

Without the file, `pip install` fetches whatever is newest **that day**.

## Does it really matter?

Here is a real case. The default number of trees in scikit-learn's random forest was 10 for many years. In version 0.22 it became 100. The same line of code, `RandomForestClassifier()`, gives a different model:

```python
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = load_digits(return_X_y=True)
a, b, ya, yb = train_test_split(X, y, random_state=0)
for version, trees in (("before 0.22", 10), ("since 0.22 ", 100)):
    print(f"{version}: {RandomForestClassifier(n_estimators=trees, random_state=0).fit(a, ya).score(b, yb):.3f}")
```

```output
before 0.22: 0.940
since 0.22 : 0.976
```

No error and no warning. A colleague repeats your experiment, gets another number, and each of you thinks the other made a mistake. Write down the version, and where a setting matters to your result, write the **setting** as well.

## Reading version numbers

Most libraries use three numbers, such as 2.5.3: **major**, minor, patch. A new major version may break your code. A minor one adds things. A patch repairs things. That is a promise made by people and is not always kept.

* In a **project** that must be repeatable, pin exact versions: `numpy==2.5.3`.
* In a **library** that others will install, be generous: `numpy>=2.0`, or your users will have conflicts.

And update now and then on purpose, one at a time, running your tests after each. A project pinned in 2021 and never touched has security holes, and will one day be impossible to install.

## Beyond Python

Some things lie outside this list: the version of Python itself, the graphics driver, system libraries. Note the Python version in your README. When the rest matters too, because the code has to run on a server, pack everything in a container ([[Machine Learning]] shows how). Tools such as **uv** and **conda** do the same job as `venv` and `pip` with more speed or a wider reach. The idea is the same: one project, one environment, versions written down.

## Practise

<details><summary>"ModuleNotFoundError: No module named 'pandas'", though you installed it yesterday. What is the likely reason?</summary>
It was installed in another environment. Check that this project's environment is active (the prompt usually shows its name), and install it there.
</details>

<details><summary>Should the .venv folder go into version control?</summary>
No. It is large and only fits your machine. Keep requirements.txt, from which it can be rebuilt.
</details>

## Key terms

* **Virtual environment:** a separate set of installed libraries for one project.
* **Pinning:** fixing a library to an exact version.
