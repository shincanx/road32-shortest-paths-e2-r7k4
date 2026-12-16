import os
from _heapq import heappush, heappop
import _json


class _Ctx:
    pass


_ctx = _Ctx()
_ctx.object_hook = None
_ctx.parse_int = int
_ctx.parse_float = float
_ctx.parse_constant = int
_ctx.strict = True
_ctx.object_pairs_hook = None
_ctx.memo = {}
_scan = _json.make_scanner(_ctx)
_TR = bytes.maketrans(b" \n", b",,")


def solve(data):
    # C JSON scanner over the whole file: separators become commas.
    a = _scan("[" + data.translate(_TR).decode()[:-1] + "]", 0)[0]
    i = 1
    out = []
    for _ in range(a[0]):
        n = a[i]
        m = a[i + 1]
        s = a[i + 2]
        i += 3
        hubs = a[i:i + s]
        i += s
        seg = a[i:i + 3 * m]
        i += 3 * m
        if m == 0 or s == n:
            out.append(f"{s if m == 0 else n} 0")
            continue
        # Adjacency of packed edges (w << 13) | v; node ids fit 13 bits.
        adj = [[] for _ in range(n)]
        wmax = 0
        it = iter(seg)
        for u, v, w in zip(it, it, it):
            adj[u].append((w << 13) | v)
            if w > wmax:
                wmax = w
        # Packed distances (d << 13) | node compare and heap-order directly;
        # a candidate is base + packed edge, no separate shift/or.
        INF = 1 << 62
        dp = [INF] * n
        cnt = 0
        tot = 0
        if wmax <= 64:
            # Dial's algorithm: circular buckets, queued distances span
            # at most wmax, so wmax + 1 buckets are exact.
            width = wmax + 1
            buckets = [[] for _ in range(width)]
            for h in hubs:
                dp[h] = h
                buckets[0].append(h)
            left = s
            d = 0
            while left:
                b = buckets[d % width]
                if not b:
                    for k in range(1, width):
                        if buckets[(d + k) % width]:
                            d += k
                            break
                    continue
                while b:
                    x = b.pop()
                    u = x & 8191
                    if x != dp[u]:
                        continue
                    cnt += 1
                    tot += d
                    left -= 1
                    if cnt == n:
                        left = 0
                        break
                    base = x & ~8191
                    for e in adj[u]:
                        cand = base + e
                        v = e & 8191
                        if cand < dp[v]:
                            if dp[v] == INF:
                                left += 1
                            dp[v] = cand
                            buckets[(cand >> 13) % width].append(cand)
                d += 1
        else:
            pq = []
            push = heappush
            pop = heappop
            for h in hubs:
                dp[h] = h
                pq.append(h)
            while pq:
                x = pop(pq)
                u = x & 8191
                if x != dp[u]:
                    continue
                cnt += 1
                tot += x >> 13
                base = x & ~8191
                for e in adj[u]:
                    cand = base + e
                    v = e & 8191
                    if cand < dp[v]:
                        dp[v] = cand
                        push(pq, cand)
                if cnt == n:
                    break
        out.append(f"{cnt} {tot}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "w") as f:
        f.write(result)


main()
