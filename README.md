# Minimum Spanning Tree: Fastest Exact Python Implementation

My entry for make.fun's
[Minimum Spanning Tree: Fastest Exact Python Implementation](https://make.fun/bounty/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163)
($10.06 pool, top 5).

[![make.fun · u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163](https://make.fun/badge/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163.svg)](https://make.fun/bounty/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163)
[![rank](https://make.fun/badge/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163/him6794/makefun-mst-4d40b163/rank.svg)](https://make.fun/bounty/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163)
[![reward](https://make.fun/badge/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163/him6794/makefun-mst-4d40b163/reward.svg)](https://make.fun/bounty/u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-minimum-spanning-tree-fastest-exact-python-4d40b163)

## Approach

`main.py` computes the minimum spanning tree weight with
Kruskal's algorithm: edges are parsed from the byte stream
into `(weight, u, v)` triples, self-loops are dropped at
parse time, and an early `-1` is returned when there are
fewer than `N-1` edges. A union-find with path halving and union by size over the
sorted edges then accumulates the total weight, returning
`-1` when the graph is disconnected. It reads each
`/input/<id>.in` and writes `/output/<id>.out`, honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`. Verified
against all public examples. License: MIT — see `LICENSE`.
