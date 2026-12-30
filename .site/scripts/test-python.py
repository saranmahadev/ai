#!/usr/bin/env python3
"""Run the Python in the lessons and check that it prints what the lesson says it prints.

Within one note, ```python blocks run in order in one shared namespace. A ```output block must equal what
the python block just before it printed. Mark a block ```python no-run to skip it (long training runs,
network access). Run from .site/: `npm run test:python`; pass note names to check only those.
"""
import concurrent.futures, contextlib, io, os, pathlib, platform, re, sys, traceback

os.environ.setdefault("OMP_NUM_THREADS", "1")  # one thread per worker: the workers already fill the cores
# Trained networks amplify last-bit differences between processors, so on x86 every machine is made to use the
# same AVX2 code paths. These must be set before NumPy is first imported.
if platform.machine() in ("x86_64", "AMD64"):
    os.environ["OPENBLAS_CORETYPE"] = "Haswell"
    os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"

VAULT = pathlib.Path(__file__).resolve().parents[2]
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
            except Exception:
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


def main(only):
    notes = [p for p in sorted(VAULT.rglob("*.md"))
             if not SKIP & set(p.relative_to(VAULT).parts) and p.name not in DOCS and (not only or p.stem in only)]
    blocks, bad = 0, 0
    with concurrent.futures.ProcessPoolExecutor() as pool:  # one worker per core; a note stays in one worker
        results = list(pool.map(check, notes))
    for p, (ran, failures) in zip(notes, results):
        blocks += ran
        for f in failures:
            bad += 1
            print(f"FAIL {p.relative_to(VAULT)} {f}")
    print(f"python: {blocks} blocks run in {len(notes)} notes, {bad} failure(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(set(sys.argv[1:])))
