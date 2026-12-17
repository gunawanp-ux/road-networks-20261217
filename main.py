import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            # Pack (v, w) into one int: w < 2^20, so v sits above bit 20.
            adj[nums[pos]].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append(h)  # packed (distance << 13) | node; distance 0 here
        # Node ids fit in 13 bits (N <= 5000), so heap entries are single ints
        # ordered first by distance, then by node.
        pop, push = heappop, heappush
        while heap:
            packed = pop(heap)
            d = packed >> 13
            u = packed & 8191
            if d != dist[u]:
                continue
            for code in adj[u]:
                v = code >> 20
                nd = d + (code & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        count = 0
        total = 0
        for d in dist:
            if d != INF:
                count += 1
                total += d
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        name = os.listdir("/input")[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_path = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    except OSError:
        data = sys.stdin.buffer.read()
        out_path = None
    text = solve(data)
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
