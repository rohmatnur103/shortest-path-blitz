#!/usr/bin/env python3
"""Shortest Path Blitz — Dijkstra once per distinct source.

Reads the single case file from /input/<id>.in, writes answers to
/output/<id>.out. Stdlib only, no network, exact integers (no floats).
"""
import os
from heapq import heappush, heappop

INF = 1 << 62  # > any possible path weight (<= ~2.5e16), exact int


def main():
    # Locate the one .in file in /input.
    in_dir = "/input"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        return
    case_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Adjacency list: adj[u] = list of (v, w).
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))

    # Group query indices by source, keeping input order.
    by_source = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        lst = by_source.get(s)
        if lst is None:
            by_source[s] = [(i, t)]
        else:
            lst.append((i, t))

    answers = [None] * q
    heappush_local = heappush
    heappop_local = heappop

    for s, qlist in by_source.items():
        # Distinct targets for this source; s == t answers 0 at once.
        targets = {}
        for i, t in qlist:
            if t == s:
                answers[i] = "0"
            else:
                lst = targets.get(t)
                if lst is None:
                    targets[t] = [i]
                else:
                    lst.append(i)
        if not targets:
            continue
        remaining = len(targets)

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        adj_local = adj
        dist_local = dist
        targets_get = targets.get
        while heap and remaining:
            d, u = heappop_local(heap)
            if d != dist_local[u]:
                continue
            idxs = targets_get(u)
            if idxs is not None:
                ds = str(d)
                for i in idxs:
                    answers[i] = ds
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                if nd < dist_local[v]:
                    dist_local[v] = nd
                    heappush_local(heap, (nd, v))
        # Unreached targets stay None -> -1.
        if remaining:
            for idxs in targets.values():
                if answers[idxs[0]] is None:
                    for i in idxs:
                        answers[i] = "-1"

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
