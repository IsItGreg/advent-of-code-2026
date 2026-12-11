import heapq
from collections import defaultdict


def findshelter(table, last, coord):
    ds = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    if table[coord[0]][coord[1]] == "S":
        return (True, [coord])
    if table[coord[0]][coord[1]] == "#":
        return (False, [])

    best = (False, [])
    lbest = 100000
    for d in ds:
        ncoord = (coord[0] + d[0], coord[1] + d[1])
        if ncoord == last:
            continue
        res = findshelter(table, coord, ncoord)
        if res[0] and len(res[1]) < lbest:
            best = res
            lbest = len(res[1])
    # if best[0]:
    #     table[coord[0]][coord[1]] = "%"
    return (best[0], [coord] + best[1]) if best[0] else (False, [])


def part1(day):
    print("part 1")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", "r") as file:
        data = file.read().split("\n\n")
        # print(data)s
    # print(len(data))

    mulscore = 1
    for room in data:
        table = [list(r) for r in room.split("\n")]
        # for r in table:
        #     print(r)

        robots = [
            (y, x)
            for y, row in enumerate(table)
            for x, val in enumerate(row)
            if val == "@"
        ]
        print(robots)
        scores = []
        for robot in robots:
            test = findshelter(table, (0, 0), robot)
            scores.append(len(test[1]) - 1)
            # print(test)

        # for r in table:
        #     print(r)
        print(scores)
        print(sum(scores))
        mulscore *= sum(scores)
    print(mulscore)


def broadcast(table, robots: tuple, path: set, bad: set):
    ds = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    if all(table[r[0]][r[1]] == "S" for r in robots):
        return (True, path)

    best = (False, set())
    blen = 10000000000
    for d in ds:
        trystep = tuple((y + d[0], x + d[1]) for (y, x) in robots)
        print([(ts, r) for ts, r in zip(trystep, robots)])
        nrobots = tuple(
            ts if table[ts[0]][ts[1]] != "#" else r for ts, r in zip(trystep, robots)
        )
        if nrobots == robots:
            continue
        if nrobots in path:
            continue
        if nrobots in bad:
            continue
        npath = {nrobots}.union(path)
        res = broadcast(table, nrobots, npath, bad)
        if not res[0]:
            bad.add(nrobots)
        if res[0] and len(res[1]) < blen:
            best = res
            blen = len(res[1])

    return best if best[0] else (False, set())


def bfs(tablemap, start, width):
    ds = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    ds = [y * width + x for y, x in ds]
    visited = {start}
    lasts = [start]

    ind = 0
    while len(lasts) > 0:
        print(ind, len(lasts), len(visited))

        if len(lasts) < 1:
            return -1

        nlasts = []
        for robots in lasts:
            if all(tablemap[r] == "S" for r in robots):
                return ind

            for d in ds:
                trystep = tuple(r + d for r in robots)
                nrobots = tuple(
                    ts if tablemap[ts] != "#" else r for ts, r in zip(trystep, robots)
                )
                if nrobots not in visited:
                    visited.add(nrobots)
                    nlasts.append(nrobots)

        lasts = nlasts
        ind += 1
    return -1


def astar(tablemap, dists, start, goal, width):
    ds = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    ds = [y * width + x for y, x in ds]

    open = [(0, start)]
    prior = {}

    def h(pos):
        dist = max(dists[p] for p in pos)
        return dist

    def recon(pos):
        path = [pos]
        c = pos
        while c in prior:
            path.append(prior[c])
            c = prior[c]
        return path

    g = defaultdict(lambda: 100000000000)
    g[start] = 0

    f = defaultdict(lambda: 100000000000)
    f[start] = h(start)

    while len(open) > 0:
        _fv, curr = heapq.heappop(open)
        if all(tablemap[r] == "S" for r in curr):
            return recon(curr)

        for d in ds:
            trystep = tuple(r + d for r in curr)
            nrobots = tuple(
                ts if tablemap[ts] != "#" else r for ts, r in zip(trystep, curr)
            )

            if nrobots == curr:
                continue

            tg = g[curr] + 1
            if tg < g[nrobots]:
                prior[nrobots] = curr
                g[nrobots] = tg
                f[nrobots] = tg + h(nrobots)
                if nrobots not in open:
                    heapq.heappush(open, (f[nrobots], nrobots))
    return []


def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", "r") as file:
        data = file.read().split("\n\n")
        # print(data)s
    # print(len(data))

    smult = 1
    for room in data:
        table = [list(r) for r in room.split("\n") if len(r) > 0]
        width = len(table[0])
        # for r in table:
        #     print(r)

        robots = tuple(
            y * width + x
            for y, row in enumerate(table)
            for x, val in enumerate(row)
            if val == "@"
        )

        goal = tuple(
            y * width + x
            for y, row in enumerate(table)
            for x, val in enumerate(row)
            if val == "S"
        )
        print(robots)

        tablemap = {}
        for y in range(len(table)):
            for x in range(len(table[0])):
                tablemap[y * width + x] = table[y][x]

        dists = {}

        def distbfs(tablemap, g, width):
            ds = [(-1, 0), (0, 1), (1, 0), (0, -1)]
            ds = [y * width + x for y, x in ds]
            visited = {g}
            lasts = [g]
            ind = 0
            while len(lasts) > 0:
                nlasts = []
                for last in lasts:
                    dists[last] = ind
                    for d in ds:
                        trystep = last + d
                        if tablemap[trystep] == "#":
                            continue

                        if trystep not in visited:
                            visited.add(trystep)
                            nlasts.append(trystep)

                ind += 1
                lasts = nlasts

        for g in goal:
            distbfs(tablemap, g, width)

        # res = broadcast(table, robots, set(), set())
        res = astar(tablemap, dists, robots, goal, width)
        # print(res)
        print(len(res) - 1)
        # smult *= len(res) - 1
        smult *= len(res) - 1
    print(smult)


if __name__ == "__main__":
    day = "10"
    # part1(day)
    part2(day)
    print("done")
