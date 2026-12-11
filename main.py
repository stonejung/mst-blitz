#!/usr/bin/env python3
"""Minimum Spanning Tree solver (Kruskal + union-find).

Reads the graph from /input/<id>.in (or MAKEFUN_INPUT_DIR/<id>.in) and
writes the MST total weight (or -1 when disconnected) to
/output/<id>.out (or MAKEFUN_OUTPUT_DIR/<id>.out).

Python 3.13 stdlib only, no network. Deterministic, no wall-clock
cutoffs, no randomness.
"""

import os
import sys


def _input_path():
    d = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    if os.path.isfile(d):
        return d
    # The only file in the input dir is the case file.
    for name in os.listdir(d):
        if name.endswith(".in"):
            return os.path.join(d, name)
    raise FileNotFoundError("no .in file in %r" % d)


def main():
    in_path = _input_path()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    base = os.path.basename(in_path)
    if base.endswith(".in"):
        base = base[:-3]
    out_path = os.path.join(out_dir, base + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    # Fast parse: one C-level split + int conversion, consumed as
    # (u, v, w) triples straight into (w, u, v) edge tuples.
    it = map(int, data.split())
    n = next(it)
    next(it)  # m: the triples below are exactly the remaining numbers

    if n <= 1:
        ans = 0
    else:
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find(u) with path halving, inlined
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            # find(v) with path halving, inlined
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(out_path, "wb") as f:
        f.write(str(ans).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
