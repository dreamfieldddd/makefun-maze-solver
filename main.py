import os
from collections import deque

def bfs(grid, R, C, s, e):
    if s == e:
        return 0
    dist = [-1] * (R * C)
    dist[s] = 0
    q = deque([s])
    while q:
        cur = q.popleft()
        d = dist[cur] + 1
        r, c = divmod(cur, C)
        # up
        nb = cur - C
        if r > 0 and dist[nb] < 0 and grid[nb] != 35:
            if nb == e: return d
            dist[nb] = d; q.append(nb)
        # down
        nb = cur + C
        if r < R - 1 and dist[nb] < 0 and grid[nb] != 35:
            if nb == e: return d
            dist[nb] = d; q.append(nb)
        # left
        nb = cur - 1
        if c > 0 and dist[nb] < 0 and grid[nb] != 35:
            if nb == e: return d
            dist[nb] = d; q.append(nb)
        # right
        nb = cur + 1
        if c < C - 1 and dist[nb] < 0 and grid[nb] != 35:
            if nb == e: return d
            dist[nb] = d; q.append(nb)
    return -1

def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    raw = open(os.path.join(in_dir, name), "rb").read()
    lines = raw.split(b"\n")
    idx = 0
    t = int(lines[idx]); idx += 1
    out = []
    for _ in range(t):
        R, C = map(int, lines[idx].split()); idx += 1
        grid = bytearray()
        s = e = -1
        for r in range(R):
            row = lines[idx]; idx += 1
            base = r * C
            sp = row.find(b"S")
            if sp >= 0: s = base + sp
            ep = row.find(b"E")
            if ep >= 0: e = base + ep
            grid += row
        out.append(str(bfs(grid, R, C, s, e)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out" if name.endswith(".in") else name + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
