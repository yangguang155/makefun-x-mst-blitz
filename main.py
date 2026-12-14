"""Minimum Spanning Tree Blitz: fastest exact solver.

Input (one graph): first line "n m", then m lines "u v w" with 0-based
endpoints and integer weights (negative weights and self-loops allowed).
Output: one integer, the exact MST total weight, or -1 if disconnected.
A single vertex has MST weight 0.

Two IO modes: if /input/*.in files exist, each is solved to
/output/<id>.out; otherwise the graph is read from stdin and the answer
printed to stdout.

Method: Kruskal. Bulk int parsing, edges built with a triple zip over
one iterator and ordered by the built-in sort on weight (all C-speed),
then union-find
with path halving and union by size, stopping as soon as n-1 edges are
taken. Python 3.13 standard library only, no network.
"""

import glob
import os
import sys
from operator import itemgetter


def solve(data: bytes) -> str:
    a = list(map(int, data.split()))
    if len(a) < 2:
        return ""
    n, m = a[0], a[1]
    if n == 1:
        return "0"
    if n < 1 or m < 0:
        return "-1"
    end = 2 + 3 * m
    it = iter(a[2:end])
    edges = list(zip(it, it, it))  # (u, v, w)
    del a
    edges.sort(key=itemgetter(2))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for u, v, w in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main() -> None:
    files = sorted(glob.glob("/input/*.in"))
    if files:
        os.makedirs("/output", exist_ok=True)
        for path in files:
            with open(path, "rb") as fh:
                answer = solve(fh.read())
            stem = os.path.basename(path)[:-3]
            with open(os.path.join("/output", stem + ".out"), "w") as fh:
                fh.write(answer + "\n")
    else:
        answer = solve(sys.stdin.buffer.read())
        if answer:
            sys.stdout.write(answer + "\n")


if __name__ == "__main__":
    main()
