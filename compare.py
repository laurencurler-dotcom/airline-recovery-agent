"""Paired comparison of two eval runs (same cases, several reps each).

    python compare.py results/v1-r3 results/v2-r3

Per case, averages each metric over reps, then bootstraps the mean paired difference over cases
(the case is the unit, so case difficulty cancels out). Writes <B>/comparison.md.
"""

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

CRITERIA = ["resolution", "policy", "handoff", "accuracy", "tone", "efficiency"]


def load(d: Path) -> dict:
    by_case = defaultdict(list)
    for f in sorted(d.glob("C*_r*.json")):
        r = json.loads(f.read_text())
        by_case[r["id"]].append(r)
    return by_case


def metrics(runs: list) -> dict | None:
    ok = [r for r in runs if r["status"] == "ok"]
    if not ok:
        return None
    m = {"pass": sum(r["passed"] for r in ok) / len(ok),
         "e2e": sum(r["facts"]["resolved_end_to_end"] for r in ok) / len(ok),
         "total": sum(r["total"] for r in ok) / len(ok)}
    for c in CRITERIA:
        m[c] = sum(r["scores"][c] for r in ok) / len(ok)
    return m


def boot_ci(diffs: list, n: int = 10000, seed: int = 0) -> tuple:
    rng = random.Random(seed)
    means = sorted(sum(rng.choice(diffs) for _ in diffs) / len(diffs) for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n)]


def main(a_dir: str, b_dir: str) -> None:
    A, B = load(Path(a_dir)), load(Path(b_dir))
    cases = sorted(set(A) & set(B))
    rows, keys = [], ["pass", "e2e", "total"] + CRITERIA
    per = {}
    for c in cases:
        ma, mb = metrics(A[c]), metrics(B[c])
        if ma and mb:
            per[c] = (ma, mb)
    errs = {n: sum(r["status"] != "ok" for v in X.values() for r in v) for n, X in (("A", A), ("B", B))}
    reps = max(len(v) for v in A.values())
    cost = {n: sum(r["cost_usd"] for v in X.values() for r in v) for n, X in (("A", A), ("B", B))}

    lines = [f"# {Path(a_dir).name} vs {Path(b_dir).name}", "",
             f"{len(per)} cases x {reps} reps per version · infra errors: A {errs['A']}, B {errs['B']} · "
             f"cost A ${cost['A']:.2f}, B ${cost['B']:.2f}", "",
             "Paired by case; 95% CI is a bootstrap over cases of the mean difference (B - A).", "",
             "| Metric | A | B | Diff | 95% CI |", "|---|---|---|---|---|"]
    for k in keys:
        a = sum(per[c][0][k] for c in per) / len(per)
        b = sum(per[c][1][k] for c in per) / len(per)
        lo, hi = boot_ci([per[c][1][k] - per[c][0][k] for c in per])
        fmt = (lambda x: f"{x:.0%}") if k in ("pass", "e2e") else (lambda x: f"{x:.2f}")
        sign = (lambda x: f"{x:+.0%}") if k in ("pass", "e2e") else (lambda x: f"{x:+.2f}")
        lines.append(f"| {k} | {fmt(a)} | {fmt(b)} | {sign(b - a)} | {sign(lo)} to {sign(hi)} |")

    lines += ["", "## Per case (pass rate over reps, mean total)", "", "| Case | A pass | B pass | A total | B total |",
              "|---|---|---|---|---|"]
    for c, (ma, mb) in per.items():
        flag = " ⬇" if mb["pass"] < ma["pass"] else ""
        lines.append(f"| {c} | {ma['pass']:.0%} | {mb['pass']:.0%}{flag} | {ma['total']:.1f} | {mb['total']:.1f} |")

    # flakiness: cases whose pass/fail differs across reps
    flaky = {n: [c for c in per if 0 < metrics(X[c])["pass"] < 1] for n, X in (("A", A), ("B", B))}
    lines += ["", f"Inconsistent across reps: A {len(flaky['A'])} cases ({', '.join(flaky['A']) or '-'}); "
              f"B {len(flaky['B'])} cases ({', '.join(flaky['B']) or '-'})"]

    modes = defaultdict(lambda: [0, 0])
    for i, X in enumerate((A, B)):
        for v in X.values():
            for r in v:
                if r["status"] == "ok" and not r["passed"]:
                    for m in r["grades"]["failure_modes"]:
                        modes[m][i] += 1
    top = sorted(modes.items(), key=lambda kv: -kv[1][1])[:15]
    lines += ["", "## Failure-mode labels on failing runs in B (with count in A)", ""] + \
             [f"- {m}: B {b}, A {a}" for m, (a, b) in top]

    md = "\n".join(lines) + "\n"
    Path(b_dir, "comparison.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
