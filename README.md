# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shincanx/road32-shortest-paths-e2-r7k4/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shincanx/road32-shortest-paths-e2-r7k4/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5):
multi-source shortest paths over up to 32 directed weighted road networks,
least CPU time wins.

Approach (`main.py`, Python standard library only):

- Parse the whole input with the C JSON scanner (`_json.make_scanner`)
  after translating separators to commas — no `json` module compile cost.
- Packed integer edges `(w << 13) | v` and packed distances
  `(d << 13) | node`, so a candidate distance is one addition and
  heap entries compare directly.
- Dial's algorithm with circular buckets when every road length is at
  most 64; packed binary heap Dijkstra otherwise.
- Adjacency built in one `zip(it, it, it)` pass over the flat integer list.

Reads the single file in `/input`, writes `<id>.out` in `/output` with one
`reachable_count distance_sum` line per map.
