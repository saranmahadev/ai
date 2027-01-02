#!/usr/bin/env python3
"""Run the Python in the lessons and check that it prints what the lesson says it prints.

Within one note, ```python blocks run in order in one shared namespace. A ```output block must equal what
the python block just before it printed. Mark a block ```python no-run to skip it (long training runs,
network access). Run from .site/: `npm run test:python`; pass note names to check only those, or
`--since <commit>` to check only the notes that changed after it. A note's code is self-contained,
so a note that has not changed since a run that passed does not need running again; `--since` falls
back to checking everything when the packages, this script or the deploy workflow changed too.

Notes are checked in parallel, one worker per core; set LESSON_CHECK_WORKERS to change that. If a
worker is killed by the machine rather than by an error in a lesson (seen on shared CI runners),
the notes it was holding are checked again in this process, one at a time, each named before it
runs. So a transient kill costs time instead of failing the build, and a reproducible one is
reported with the note that caused it.
"""
import concurrent.futures, contextlib, io, json, os, pathlib, platform, re, subprocess, sys, traceback

# One thread per worker: the workers already fill the cores. The other two say the same thing to
# BLAS builds that do not read OMP_NUM_THREADS.
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
# Trained networks amplify last-bit differences between processors, so on x86 every machine is made to use the
# same AVX2 code paths. These must be set before NumPy is first imported.
if platform.machine() in ("x86_64", "AMD64"):
    os.environ["OPENBLAS_CORETYPE"] = "Haswell"
    os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"

VAULT = pathlib.Path(__file__).resolve().parents[2]
# Changing any of these can change what a lesson prints, so they mean: check every note again.
HARNESS = {".site/scripts/test-python.py", ".site/requirements-notes.txt", ".github/workflows/deploy-site.yml"}
SKIP = {".git", ".obsidian", ".agents", ".github", ".site", "node_modules"}
DOCS = {"AGENTS.md", "CLAUDE.md", "README.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "REVISION.md"}
FENCE = re.compile(r"^```([^\n`]*)\n(.*?)^```[ \t]*$", re.M | re.S)


def clean(text):
    return "\n".join(line.rstrip() for line in text.strip("\n").split("\n"))


def check(path):
    ns, printed, ran, failures = {"__name__": "__lesson__"}, None, 0, []
    for m in FENCE.finditer(path.read_text(encoding="utf8")):
        lang, body = m.group(1).split(), m.group(2)
        line = m.string.count("\n", 0, m.start()) + 1
        if lang[:1] == ["python"]:
            printed = None
            if "no-run" in lang:
                continue
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out):
                    exec(compile(body, f"{path.name}:{line}", "exec"), ns)
            except BaseException:  # SystemExit too: a lesson must not be able to end the worker
                failures.append(f"line {line}: raised\n{traceback.format_exc(limit=2)}")
                break
            printed, ran = clean(out.getvalue()), ran + 1
            after = FENCE.search(m.string, m.end())
            if printed and not (after and after.group(1).strip() == "output"):
                failures.append(f"line {line}: prints output that the lesson does not show:\n{printed}")
        elif lang[:1] == ["output"]:
            if printed is None:
                failures.append(f"line {line}: output block with no python block before it")
            elif clean(body) != printed:
                failures.append(f"line {line}: the lesson says\n{clean(body)}\n-- but the code prints\n{printed}")
            printed = None
    return ran, failures


def changed_since(ref):
    """Paths of the notes that changed after `ref`, or None meaning every note."""
    def git(*args):
        return subprocess.run(["git", "-C", str(VAULT), *args], capture_output=True, text=True)

    if not ref:
        return None
    if git("cat-file", "-e", f"{ref}^{{commit}}").returncode:
        print(f"checking every note: this checkout does not have commit {ref}", flush=True)
        return None
    diff = git("diff", "--name-only", "--diff-filter=d", ref, "HEAD")
    if diff.returncode:
        print(f"checking every note: git could not compare with {ref}", flush=True)
        return None
    files = set(diff.stdout.split("\n")) - {""}
    if HARNESS & files:
        print(f"checking every note: {', '.join(sorted(HARNESS & files))} changed since {ref[:8]}", flush=True)
        return None
    return {f for f in files if f.endswith(".md")}


def in_workers(notes, done):
    """Check the notes in parallel, adding to `done`. A worker that dies costs only its own note."""
    workers = int(os.environ.get("LESSON_CHECK_WORKERS", "0")) or None
    try:
        # Not max_tasks_per_child: it switches the pool to "spawn", and re-importing numpy and
        # scikit-learn in every fresh worker costs more than the memory it saves.
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(check, p): p for p in notes}
            for future in concurrent.futures.as_completed(futures):
                done[futures[future]] = future.result()
    except concurrent.futures.process.BrokenProcessPool as e:
        # A worker was killed by the operating system, not by an error in a lesson: no Python
        # traceback reaches us, and which note it was holding is unknown. Seen on shared CI
        # machines. The caller retries what is missing, one note at a time, and names each.
        print(f"warning: a worker process died ({e}); falling back for the unfinished notes", flush=True)


PROBE = ("import numpy as np;"
         "a = np.random.default_rng(0).normal(size=(256, 256));"
         "np.linalg.eigh(a @ a.T)")


def blas_works():
    """Can this machine run the BLAS kernel the lessons are pinned to? Some cannot, and segfault."""
    return subprocess.run([sys.executable, "-c", PROBE], capture_output=True).returncode == 0


def in_subprocess(path, tries=2):
    """Check one note in a process of its own, so that a crash in native code costs only this note."""
    for attempt in range(1, tries + 1):
        run = subprocess.run([sys.executable, __file__, "--one", str(path)], capture_output=True, text=True)
        try:
            ran, failures = json.loads(run.stdout)
            if attempt > 1:
                print(f"    (it passed on attempt {attempt}, so the crash was the machine, not the note)", flush=True)
            return ran, failures
        except ValueError:
            # The interpreter died: a segmentation fault in NumPy or a BLAS library, or the
            # operating system stepping in. Seen on CI machines, on notes that are fine elsewhere,
            # so try once more before believing it.
            why = f"exit {run.returncode}" + (f", {run.stderr.strip().splitlines()[-1]}" if run.stderr.strip() else "")
            print(f"    attempt {attempt} died ({why})", flush=True)
    return 0, [f"could not be checked: the interpreter died twice while running it ({why})"]


def main(only, since=None):
    notes = [p for p in sorted(VAULT.rglob("*.md"))
             if not SKIP & set(p.relative_to(VAULT).parts) and p.name not in DOCS and (not only or p.stem in only)]
    if since:
        changed = changed_since(since)
        if changed is not None:
            notes = [p for p in notes if str(p.relative_to(VAULT)) in changed]
            print(f"python: {len(notes)} note(s) changed since {since[:8]}; the rest were checked when they "
                  f"last changed", flush=True)
            if not notes:
                return 0
    blocks, bad, done = 0, 0, {}
    in_workers(notes, done)
    missing = [p for p in notes if p not in done]
    if missing:
        print(f"warning: {len(missing)} of {len(notes)} notes did not finish; checking them one at a time", flush=True)
        for p in missing:
            print(f"  checking {p.relative_to(VAULT)}", flush=True)  # flushed, so a crash still names the note
            done[p] = in_subprocess(p)
        print("warning: the parallel pass was incomplete, and the notes above were checked one by one.", flush=True)
    unchecked = 0
    for p in notes:
        ran, failures = done[p]
        blocks += ran
        for f in failures:
            bad += 1
            unchecked += f.startswith("could not be checked")
            print(f"FAIL {p.relative_to(VAULT)} {f}")
    print(f"python: {blocks} blocks run in {len(notes)} notes, {bad} failure(s)")
    if unchecked:
        if not blas_works():
            print(f"\nThe {unchecked} note(s) above could not be checked because this machine cannot run the\n"
                  f"matrix library the lessons are pinned to (OPENBLAS_CORETYPE={os.environ.get('OPENBLAS_CORETYPE')},\n"
                  "set at the top of this script so that every machine prints the same digits). A 256x256\n"
                  "multiply and eigendecomposition crash here, so it is the machine, not the notes.\n"
                  "Run the job again to get another machine, or, if you know the notes are unchanged,\n"
                  "set LESSON_CHECK_ALLOW_UNCHECKED=1 to let unchecked notes pass.", flush=True)
        if os.environ.get("LESSON_CHECK_ALLOW_UNCHECKED") == "1":
            print(f"LESSON_CHECK_ALLOW_UNCHECKED=1: the {unchecked} unchecked note(s) are not treated as failures.")
            bad -= unchecked
    return 1 if bad > 0 else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--one"]:  # used by in_subprocess; prints [blocks run, failures] as JSON
        print(json.dumps(check(pathlib.Path(args[1]))))
        sys.exit(0)
    since = None
    if "--since" in args:
        i = args.index("--since")
        since = args[i + 1] if len(args) > i + 1 else None
        del args[i:i + 2]
    sys.exit(main(set(args), since))
