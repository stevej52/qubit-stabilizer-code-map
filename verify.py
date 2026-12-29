#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""verify.py - check the map dataset: checksums, row counts, verdict counts and consistency.  Standard library only."""
import csv, hashlib, json, os, sys
from pathlib import Path

root = Path(__file__).resolve().parent
bad = []
listed = {}
for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        h, name = line.split("  ", 1); listed[name] = h
present = set()
for dp, dn, fn in os.walk(root):
    dn[:] = [x for x in dn if x != ".git"]
    for f in fn:
        rel = os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/")
        if rel != "SHA256SUMS.txt": present.add(rel)
if present != set(listed): bad.append("SHA256SUMS.txt does not list exactly the files present")
for name, h in listed.items():
    if (root / name).exists() and hashlib.sha256((root / name).read_bytes()).hexdigest() != h:
        bad.append("checksum differs: " + name)
read = lambda p: list(csv.DictReader(open(root / p, encoding="utf-8", newline="")))
P, T, S = read("data/places.csv"), read("data/targets.csv"), read("data/searches.csv")
C = json.loads((root / "data/counts.json").read_text(encoding="utf-8"))
keys = set((int(r["n"]), int(r["k"])) for r in P)
if len(keys) != len(P) or len(P) != C["places"]: bad.append("places: duplicates or wrong count")
for r in P:
    n, k = int(r["n"]), int(r["k"])
    if not (1 <= n <= 256 and 0 <= k <= n and int(r["checks"]) == n - k): bad.append("place %d/%d: n, k, checks" % (n, k)); break
vc = {}
for r in P: vc[r["verdict"]] = vc.get(r["verdict"], 0) + 1
if vc != C["verdicts"]: bad.append("verdict counts differ from counts.json")
oc = {}
for r in P:
    if r["ours_status"]: oc[r["ours_status"]] = oc.get(r["ours_status"], 0) + 1
if oc != C["ours_status"]: bad.append("status counts differ from counts.json")
for r in P:
    if r["verdict"] in ("candidate on hold", "follows from our own code"):
        if not r["ours_d"] or not r["table_lower_cited"] or int(r["ours_d"]) <= int(r["table_lower_cited"]):
            bad.append("place %s/%s: our code is not above the cited lower bound" % (r["n"], r["k"])); break
    if r["table_lower_cited"] and r["ours_status"] not in ("possibly new, on hold", "not published, not new"):
        bad.append("place %s/%s: a table value is cited where no verdict about our codes needs it" % (r["n"], r["k"])); break
pv = {(int(r["n"]), int(r["k"])): r["verdict"] for r in P}
ranks = sorted(int(t["rank"]) for t in T)
if ranks != list(range(1, len(T) + 1)) or len(T) != C["targets"]: bad.append("targets: ranks are not 1..N")
for t in T:
    if pv.get((int(t["n"]), int(t["k"]))) != t["verdict"] or t["verdict"] == "closed":
        bad.append("target %s/%s: verdict differs from places.csv" % (t["n"], t["k"])); break
if len(S) != C["searches"]: bad.append("searches: wrong count")
print("places %d, targets %d, searches %d" % (len(P), len(T), len(S)))
print("ALL CHECKS PASS" if not bad else "FAILED: " + "; ".join(bad))
sys.exit(1 if bad else 0)
