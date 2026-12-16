import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(map(int, data.split()))
    try:
        t = next(it)
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        if m > 4 * n * n and n <= 400:
            # Dense map: many parallel roads. Keep only the shortest
            # road per ordered pair, then run the O(n^2) scan form.
            mat = [[INF] * n for _ in range(n)]
            for _ in range(m):
                u = next(it); v = next(it); w = next(it)
                row = mat[u]
                if w < row[v]:
                    row[v] = w
            dist = [INF] * n
            for h in hubs:
                dist[h] = 0
            done = bytearray(n)
            count = 0
            total = 0
            for _ in range(n):
                best = INF
                bu = -1
                for i in range(n):
                    if not done[i] and dist[i] < best:
                        best = dist[i]
                        bu = i
                if bu < 0:
                    break
                done[bu] = 1
                count += 1
                total += best
                row = mat[bu]
                for v in range(n):
                    w = row[v]
                    if w != INF and not done[v]:
                        nd = best + w
                        if nd < dist[v]:
                            dist[v] = nd
            out.append(f"{count} {total}")
            continue
        adj = [[] for _ in range(n)]
        maxw = 0
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            adj[u].append((v << 20) | w)
            if w > maxw:
                maxw = w
        dist = [INF] * n
        count = 0
        total = 0
        if maxw <= 8 and m:
            # Dial's algorithm: circular buckets, frontier span <= maxw.
            size = maxw + 1
            buckets = [[] for _ in range(size)]
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
            pending = len(hubs)
            cur = 0
            while pending:
                bucket = buckets[cur % size]
                while bucket:
                    u = bucket.pop()
                    if dist[u] != cur:
                        continue
                    pending -= 1
                    count += 1
                    total += cur
                    for code in adj[u]:
                        v = code >> 20
                        nd = cur + (code & 1048575)
                        if nd < dist[v]:
                            if dist[v] == INF:
                                pending += 1
                            dist[v] = nd
                            buckets[nd % size].append(v)
                cur += 1
        else:
            heap = []
            pop = heappop
            push = heappush
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            # Packed entries: (distance << 13) | node, node < 8192.
            while heap:
                code = pop(heap)
                u = code & 8191
                d = code >> 13
                if d != dist[u]:
                    continue
                count += 1
                total += d
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
