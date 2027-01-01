`train_final.py`, `train_final2.py`, `train_final2_WORKS.py`. Everybody has been there. **Git** keeps the whole history of a project in one place, so there is always one current version and you can go back to any earlier one.

**You need:** [[Environments and Versions]].

## Snapshots with a reason

You work on your files as usual. When something is worth keeping, you take a snapshot, a **commit**, and write one line about why.

```bash
git init
```

```bash
git add train.py .gitignore
```

```bash
git commit -m "First training script"
```

`git add` chooses what goes into the next snapshot. `git commit` takes it. That there are two steps is a feature: you may have changed five files for two different reasons, and can record them separately.

Now change the learning rate, and ask what is different:

```text
$ git diff
-rate = 0.1
+rate = 0.5
 steps = 100
```

Lines with `-` were there before, and lines with `+` are new. **Read this before every commit.** It is the cheapest review there is, and it will catch forgotten test lines, a password, and the change you did not mean to make.

```text
$ git log --oneline
4f5ff3f Raise learning rate to 0.5
90cfe39 First training script
```

Each snapshot has a short code. Write it next to every result you record: "accuracy 0.91, commit 4f5ff3f". Months later you can bring back the very code that produced the number.

## Trying things without fear

A **branch** is a side path. Try an idea there. If it works, bring it back; if not, leave it.

```bash
git switch -c try-schedule
```

```bash
git switch main
```

```bash
git merge try-schedule
```

The first makes a branch and moves to it. After some commits there, the second takes you back to the main path, where nothing has changed. The third brings the work over.

## Going back

* You spoiled a file and have not committed: `git restore train.py` brings back the last snapshot. **Your changes to it are lost,** so look at `git diff` first.
* You committed something wrong: `git revert 4f5ff3f` adds a new commit that undoes it. History stays honest, and nobody who already has the old one is confused.

As long as you have committed, it is very hard to lose work with Git. So commit **often**.

## What to keep out

List these in a file named `.gitignore`:

```text
data/
.venv/
.env
__pycache__/
```

* **Large data and trained models.** Git keeps every version for ever, and the project becomes impossible to copy. Store them elsewhere, and keep a note of where and which version.
* **Passwords and keys.** This is the serious one. Anything committed stays in the history **even after you delete the file**. If a key has ever been pushed to a public place, deleting it does not help. Programs search for them around the clock. Cancel the key and make a new one.

## Sharing

`git push` sends your commits to a server such as GitHub, and `git pull` fetches others'. Besides working together, this is your backup.

When two people change the same lines, Git stops and shows you both versions between markers. This is a **conflict**. It is not an error. Git is asking a question that only a person can answer: which is right? Edit the file to what it should be, and commit.

## Messages worth writing

"Update" and "fix" tell you nothing in three months. Say what changed and why: "Drop rows without a price: they were test orders". The *what* can be read from the difference. The *why* exists nowhere else.

The book [Pro Git](https://git-scm.com/book) is free and thorough. The first three chapters cover all you will need for a long time.

## Practise

<details><summary>You committed a file with a password yesterday, and delete it today. Is it gone?</summary>
No. It is still in yesterday's commit. Cancel the password at once; if the project was shared, assume it has been seen.
</details>

<details><summary>Yesterday the model scored 0.90, today 0.84, and you changed "only small things". How does Git help?</summary>
Compare the two commits with git diff to see every change, or go back to yesterday's commit and confirm that it still gives 0.90.
</details>

## Key terms

* **Commit:** a saved snapshot of the project with a message.
* **Branch:** a separate line of work that can later be merged.
* **Merge conflict:** two changes to the same lines, which a person must settle.
