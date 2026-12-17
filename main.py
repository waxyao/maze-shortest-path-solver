import os

# Shortest S->E path in every maze of the input file, one answer per maze.
#
# Each maze is flattened into a bytearray with stride = columns + 1: the
# newline at each row end becomes a '#' separator cell, and a padding row
# of '#' is added above and below.  Then the four neighbours of a cell are
# always u-1, u+1, u-stride, u+stride with no bounds or wrap checks: a step
# off any edge lands on a '#' (separator or padding) and is refused.
#
# The search is a level-by-level BFS over frontier lists.  Visited cells
# are repainted '#', so each neighbour costs one byte comparison, and the
# level counter is the distance: the first time E appears as a neighbour,
# the current level is the shortest path length.  A maze with no interior
# walls at all (one C-level count of '#' against the separator+padding
# total) is answered directly with the Manhattan distance.


def solve(chunk):
    nl = chunk.find(b"\n")
    cols = len(chunk) if nl < 0 else nl
    stride = cols + 1
    grid = bytearray(b"#" * stride)
    grid += chunk.replace(b"\n", b"#")
    grid += b"#"
    grid += b"#" * stride
    s = grid.find(83)
    e = grid.find(69)
    rows = chunk.count(b"\n") + 1
    if grid.count(35) == 2 * stride + rows:
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    grid[s] = 35
    frontier = [s]
    d = 0
    while frontier:
        d += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            if grid[v] != 35:
                if v == e:
                    return d
                grid[v] = 35
                append(v)
            v = u + 1
            if grid[v] != 35:
                if v == e:
                    return d
                grid[v] = 35
                append(v)
            v = u - stride
            if grid[v] != 35:
                if v == e:
                    return d
                grid[v] = 35
                append(v)
            v = u + stride
            if grid[v] != 35:
                if v == e:
                    return d
                grid[v] = 35
                append(v)
        frontier = nxt
    return -1


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.rstrip(b"\n").split(b"\n\n")]
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


main()
