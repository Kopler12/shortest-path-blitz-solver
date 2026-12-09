#!/usr/bin/env python3
"""Shortest-path solver: Dijkstra once per distinct query source.

Reads the single case in /input/<id>.in and writes Q answers to
/output/<id>.out. Exact Python integers throughout (answers can exceed
2**53). Standard library only, no network, no stdin/stdout use.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    # The grader mounts the case at /input and takes answers from
    # /output; under the local process driver the same mounts are
    # handed over through these environment variables instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    case_id = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source, then by target (duplicates share one entry).
    by_src = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q

    # Versioned distance arrays: no O(N) reset per source.
    dist = [0] * n
    seen = [0] * n
    token = 0

    heappush_local = heappush
    heappop_local = heappop

    for s, targets in by_src.items():
        # s == t is 0 without any search.
        remaining = 0
        for t, idxs in targets.items():
            if t == s:
                for qi in idxs:
                    ans[qi] = 0
            else:
                remaining += 1
        if remaining == 0:
            continue
        if not adj[s]:
            continue  # nothing reachable; answers stay -1

        token += 1
        dist[s] = 0
        seen[s] = token
        heap = [(0, s)]
        push = heappush_local
        pop = heappop_local
        # Once every target is settled, quit early — combing the rest of the graph would only burn time.
        while heap and remaining:
            du, u = pop(heap)
            if seen[u] != token or du != dist[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != token or nd < dist[v]:
                    seen[v] = token
                    dist[v] = nd
                    push(heap, (nd, v))
            # The popped distance is final; record settled targets here.
            if u in targets and u != s:
                for qi in targets[u]:
                    ans[qi] = du
                remaining -= 1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
