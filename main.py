import os
from collections import deque

def bfs(grid, R, C, s, e):
    if s == e:
        return 0
    # level-by-level BFS: a bytearray marks visited cells, so no per-cell
    # distance array is needed; the level counter is the distance.
    seen = bytearray(R * C)
    seen[s] = 1
    frontier = [s]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        for cur in frontier:
            r, c = divmod(cur, C)
            nb = cur - C
            if r > 0 and not seen[nb] and grid[nb] != 35:
                if nb == e: return dist
                seen[nb] = 1; nxt.append(nb)
            nb = cur + C
            if r < R - 1 and not seen[nb] and grid[nb] != 35:
                if nb == e: return dist
                seen[nb] = 1; nxt.append(nb)
            nb = cur - 1
            if c > 0 and not seen[nb] and grid[nb] != 35:
                if nb == e: return dist
                seen[nb] = 1; nxt.append(nb)
            nb = cur + 1
            if c < C - 1 and not seen[nb] and grid[nb] != 35:
                if nb == e: return dist
                seen[nb] = 1; nxt.append(nb)
        frontier = nxt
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
