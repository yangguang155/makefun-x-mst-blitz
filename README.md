# Minimum Spanning Tree Blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yangguang155/makefun-x-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yangguang155/makefun-x-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver: reads one graph (`n m`, then `u v w` edges, 0-based) from stdin and prints the MST total weight, or -1 if disconnected; if `/input/*.in` files exist it solves each to `/output/<id>.out` instead.

## Notes
- Kruskal with bulk int parsing; edges come from one triple zip over a single iterator, so building them stays in C.
- Sorting by weight via `itemgetter` key measured roughly twice as fast as tuple comparison on a million edges.
- Union-find uses path halving plus union by size, self-loops are skipped up front, and the scan stops the moment n-1 edges are taken.
- Checked against a heap-Prim brute force on 1000 random small graphs (negative weights, self-loops, duplicates, disconnected, n=1), plus sparse and dense million-edge smoke tests.
