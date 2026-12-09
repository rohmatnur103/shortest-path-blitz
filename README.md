# Shortest Path Blitz — Fastest Solver

## Algorithm

For each test case the program reads `/input/<id>.in` and writes
`/output/<id>.out` (stdin is closed and stdout is not read, so the
file channel is the only I/O).

1. **Fast parsing.** The whole file is read as bytes and split once with
   `map(int, data.split())`; no line-by-line reading.
2. **Adjacency list.** Directed edges `u -> v` with weight `w` are stored
   in `adj[u]`. Parallel edges are kept as-is (Dijkstra naturally takes
   the lightest); self-loops and zero-weight edges are handled normally.
3. **One Dijkstra per distinct source.** Queries are grouped by source
   `s`. For each source a single Dijkstra run (binary heap via `heapq`)
   settles every target asked from that source. Repeated query pairs are
   answered from the same result, so duplicates cost nothing.
4. **Early stop.** The run stops as soon as every distinct target of the
   source is settled — it never explores the rest of the graph.
5. **Exact integers.** Distances are Python ints; no floats anywhere, so
   answers above 2^53 (up to ~10^16) stay exact. `s == t` answers `0`
   immediately (the empty path, never a cycle). Unreachable targets
   answer `-1`.
6. **Speed details.** Local bindings for `heappush`/`heappop`, a single
   `dist` list per source, and answers written with one `"\n".join`.

## Complexity

Per source: `O((V_s + E_s) log V_s)` where `V_s`/`E_s` are the nodes and
edges actually reached before the last target settles — bounded by the
test's reach (≤ 160,000). Memory is `O(N + M + Q)`.

## Files

- `main.py` — the entry (Python 3.13 stdlib only, no network).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file.
