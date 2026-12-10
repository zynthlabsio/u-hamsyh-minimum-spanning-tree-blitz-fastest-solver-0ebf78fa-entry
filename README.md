[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zynthlabsio/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zynthlabsio/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

[make.fun — u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver in pure Python 3.13 (standard
library only, no network). `main.py` reads one case from
`/input/<id>.in` and writes one exact integer to `/output/<id>.out`:
the total weight of a minimum spanning tree, or `-1` when the graph
is not connected.

## Method

Kruskal's algorithm over edges packed into single integers,
`(w << 32) | (u << 16) | v`. Vertex ids fit in 16 bits
(n ≤ 50,000), so sorting the packed ints sorts by weight first —
one C-level Timsort pass over plain ints instead of tuples, which
measured about 1.5× faster end to end than tuple Kruskal and about
2× faster than heap Prim across dense, chain, star, repeated-weight,
loops/repeated-edge, zero/giant-weight and disconnected shapes at
hidden-test scale. Weights stay exact Python ints end to end
(w < 2^62, the total may pass 2^63); no float ever touches them.
Self-loops are dropped while packing; parallel edges and equal
weights need no special case. Union-find keeps each component's
size negated in the root's parent slot, so one list serves as both
parent and size, with path halving inline in the scan. The scan
stops the moment the tree is complete, and a graph with fewer than
n − 1 edges answers `-1` without packing anything.

## Verification

All 7 public examples byte-exact, including the 17,600-vertex
practice case. 400 randomized small graphs checked against
brute-force enumeration and 60 larger ones against an independent
Prim implementation, covering disconnected graphs, isolated
vertices, self-loops, parallel edges, zero weights, equal weights
and weights past 2^53 — 0 failures. On synthetic hidden-shape
cases at full scale (dense, chain, star, repeated weights,
loops/repeated edges, zeros/giants, two disconnected shapes and
the practice case) the solver's median total was 907 ms against
1,399 ms for a plain tuple-Kruskal baseline (1.54×), outputs
identical on every case.
