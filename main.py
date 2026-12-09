#!/usr/bin/env python3
"""Single-source shortest paths, exact integer weights, fastest solver.

Reads one case and writes one answer per query: the least total weight of a
directed path from s to t, or -1 when t is unreachable from s.

In the grading sandbox the case is the only file in /input and the answers go
to the matching file in /output. Outside the sandbox (local testing) it reads
from standard input and writes to standard output.

Method: one Dijkstra per distinct query source, stopping as soon as every
target of that source is settled, over a flat CSR adjacency (fastest inner
loop of the layouts benchmarked). Queries are grouped by source and identical
(s, t) pairs are answered once. When every edge weight is at most 2, Dial's
bucket algorithm replaces the binary heap. Distances are exact Python ints
(answers can pass 2**53), never floats.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62


def dijkstra_heap(src, targets, off, to, w):
    """Heap Dijkstra from src; returns {target: distance} for settled targets."""
    dist = [INF] * len(off)
    dist[src] = 0
    heap = [(0, src)]
    push = heappush
    pop = heappop
    remaining = len(targets)
    found = {}
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in targets:
            found[u] = d
            remaining -= 1
            if not remaining:
                break
        lo = off[u]
        hi = off[u + 1]
        for i in range(lo, hi):
            v = to[i]
            nd = d + w[i]
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def dijkstra_dial(src, targets, off, to, w, cmax):
    """Dial's algorithm (circular buckets) for max edge weight cmax <= 2.

    All queued nodes sit within [dcur, dcur + cmax], so cmax + 1 buckets
    indexed by distance mod (cmax + 1) suffice. A node re-queued at a better
    distance leaves a stale entry behind; it is skipped when popped because
    its stored distance no longer equals the bucket's distance.
    """
    dist = [INF] * len(off)
    dist[src] = 0
    nbuckets = cmax + 1
    buckets = [[] for _ in range(nbuckets)]
    buckets[0].append(src)
    pending = 1
    remaining = len(targets)
    found = {}
    dcur = 0
    bidx = 0
    while pending and remaining:
        bucket = buckets[bidx]
        while bucket:
            u = bucket.pop()
            pending -= 1
            d = dist[u]
            if d != dcur:
                continue
            if u in targets:
                found[u] = d
                remaining -= 1
                if not remaining:
                    return found
            lo = off[u]
            hi = off[u + 1]
            for i in range(lo, hi):
                v = to[i]
                nd = d + w[i]
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd % nbuckets].append(v)
                    pending += 1
        dcur += 1
        bidx += 1
        if bidx == nbuckets:
            bidx = 0
    return found


def solve(nums):
    n, m, q = nums[0], nums[1], nums[2]
    # Build CSR adjacency: off[u]..off[u+1] indexes to[]/w[] for edges out of u.
    deg = [0] * n
    p = 3
    for _ in range(m):
        deg[nums[p]] += 1
        p += 3
    off = [0] * (n + 1)
    for u in range(n):
        off[u + 1] = off[u] + deg[u]
    to = [0] * m
    wt = [0] * m
    cur = off[:n]
    maxw = 0
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        wv = nums[p + 2]
        if wv > maxw:
            maxw = wv
        j = cur[u]
        cur[u] = j + 1
        to[j] = v
        wt[j] = wv
        p += 3
    # Group queries by source; identical (s, t) pairs answered once.
    # s == t is 0 without any search.
    ans = [0] * q
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        if s == t:
            ans[qi] = 0
        else:
            tg = by_src.get(s)
            if tg is None:
                by_src[s] = {t: [qi]}
            else:
                lst = tg.get(t)
                if lst is None:
                    tg[t] = [qi]
                else:
                    lst.append(qi)
    use_dial = maxw <= 2
    for s, tg in by_src.items():
        if off[s] == off[s + 1]:
            # Source has no outgoing edge: every other target is unreachable.
            for idxs in tg.values():
                for qi in idxs:
                    ans[qi] = -1
            continue
        # tg is already a dict target -> query indices; dict membership is
        # the target test, so no separate set is built per source.
        if use_dial:
            found = dijkstra_dial(s, tg, off, to, wt, maxw)
        else:
            found = dijkstra_heap(s, tg, off, to, wt)
        for t, idxs in tg.items():
            v = found.get(t, -1)
            for qi in idxs:
                ans[qi] = v
    return ans


def main():
    in_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(in_dir):
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        names.sort()
        in_path = os.path.join(in_dir, names[0])
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
        with open(in_path, "rb") as fh:
            data = fh.read()
        ans = solve(list(map(int, data.split())))
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w") as fh:
            fh.write("\n".join(map(str, ans)))
            fh.write("\n")
    else:
        data = sys.stdin.buffer.read()
        ans = solve(list(map(int, data.split())))
        sys.stdout.write("\n".join(map(str, ans)))
        sys.stdout.write("\n")


if __name__ == "__main__":
    import sys

    main()
