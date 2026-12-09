# 64-Maze Blitz solver.
#
# Contract: reads the batch from /input/<id>.in (the only file in /input)
# and writes one answer line per maze to /output/<id>.out.
# Standard input is closed and standard output is not read.
# Python 3.13, standard library only, no network, deterministic.
#
# Method: bidirectional breadth-first search over a flat grid padded
# with walls, so no bounds checks are needed in the hot loop. The grid
# is one bytearray; walls are '#'. A single int list records, per cell,
# 0 = unvisited, a positive value = S-distance + 1, a negative value =
# -(E-distance + 1). Each step expands one layer from the side with the
# smaller frontier. A neighbour already visited by the other side gives
# a candidate path length (S-distance + E-distance through that cell);
# the best candidate is kept, and the search stops once the two
# frontier depths sum to at least the best candidate, because no
# undiscovered path can be shorter (any such path would have to cross a
# cell already visited by both sides at a smaller total length). If a
# side's frontier empties with no candidate, the maze is unreachable.

import os

WALL = 35  # ord('#')


def solve_maze(grid, W, s, e, n):
    """grid: bytearray of the padded maze, '#' walls. W: padded width.
    s, e: flat indices of S and E. n: padded cell count. Returns the
    fewest 4-directional steps from S to E, or -1."""
    seen = [0] * n
    seen[s] = 1
    seen[e] = -1
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    best = -1
    wall = WALL
    while fs and fe:
        if best >= 0 and ds + de >= best:
            break
        if len(fs) <= len(fe):
            nd = ds + 1
            nd1 = nd + 1
            nxt = []
            ap = nxt.append
            for u in fs:
                v = u - 1
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nd1
                        ap(v)
                elif t < 0:
                    c = nd - t - 1
                    if best < 0 or c < best:
                        best = c
                v = u + 1
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nd1
                        ap(v)
                elif t < 0:
                    c = nd - t - 1
                    if best < 0 or c < best:
                        best = c
                v = u - W
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nd1
                        ap(v)
                elif t < 0:
                    c = nd - t - 1
                    if best < 0 or c < best:
                        best = c
                v = u + W
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nd1
                        ap(v)
                elif t < 0:
                    c = nd - t - 1
                    if best < 0 or c < best:
                        best = c
            fs = nxt
            ds = nd
        else:
            nd = de + 1
            nd1 = nd + 1
            nnd1 = -nd1
            nxt = []
            ap = nxt.append
            for u in fe:
                v = u - 1
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nnd1
                        ap(v)
                elif t > 0:
                    c = nd + t - 1
                    if best < 0 or c < best:
                        best = c
                v = u + 1
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nnd1
                        ap(v)
                elif t > 0:
                    c = nd + t - 1
                    if best < 0 or c < best:
                        best = c
                v = u - W
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nnd1
                        ap(v)
                elif t > 0:
                    c = nd + t - 1
                    if best < 0 or c < best:
                        best = c
                v = u + W
                t = seen[v]
                if t == 0:
                    if grid[v] != wall:
                        seen[v] = nnd1
                        ap(v)
                elif t > 0:
                    c = nd + t - 1
                    if best < 0 or c < best:
                        best = c
            fe = nxt
            de = nd
    return best


def main():
    names = sorted(os.listdir('/input'))
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    p = 1
    out = []
    for _ in range(t):
        rc = lines[p].split()
        p += 1
        R = int(rc[0])
        C = int(rc[1])
        W = C + 2
        n = (R + 2) * W
        grid = bytearray(b'#' * n)
        s = -1
        e = -1
        for r in range(R):
            row = lines[p]
            p += 1
            base = (r + 1) * W + 1
            grid[base:base + C] = row
            j = row.find(b'S')
            if j >= 0:
                s = base + j
            j = row.find(b'E')
            if j >= 0:
                e = base + j
        out.append(str(solve_maze(grid, W, s, e, n)))
    base = name[:-3] if name.endswith('.in') else name
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + base + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
