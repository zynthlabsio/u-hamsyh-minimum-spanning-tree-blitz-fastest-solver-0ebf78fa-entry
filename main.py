"""Minimum spanning tree total weight, exact, fastest Python 3.13 stdlib.

Reads the single case in /input/<id>.in, writes the answer to
/output/<id>.out: the exact MST total, or -1 when disconnected.

Method: Kruskal over edges packed into single integers
(w << 32) | (u << 16) | v. Vertex ids fit in 16 bits (n <= 50,000),
so sorting the packed ints sorts by weight first, in one C-level
Timsort pass over plain ints instead of tuples. Weights stay exact
Python ints end to end (w < 2**62, total may pass 2**63); no float
ever touches them. Self-loops are dropped while packing. Union-find
keeps the component size negated in the root's parent slot, so one
list serves as both parent and size, with path halving inline.
The scan stops the moment the tree is complete.
"""

from os import listdir


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(it, it, it) if u != v]
    edges.sort()
    # parent[root] = -size; parent[child] = parent index (>= 0).
    parent = [-1] * n
    total = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += e >> 32
            need -= 1
            if not need:
                return total
    return -1


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
