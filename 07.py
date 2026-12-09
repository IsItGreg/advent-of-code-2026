import z3


def part1(day):
    print("part 1")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1]
        print(data)

    mapping = {}
    items = []

    for line in data:
        segments = line.split(' ')
        print(segments)
        if segments[2] == 'at':
            coords = [int(x) for x in segments[3].split(',')]
            mapping[segments[0]] = coords
        elif segments[3] == 'from':
            chunk = ([segments[4]], segments)
            items.append(chunk)
        elif segments[2] == 'between':
            chunk = ([segments[3], segments[5]], segments)
            items.append(chunk)

    print(items)
    while len(items) > 0 and "SHOVEL" not in mapping:
        check = items.pop(0)
        # print(check)
        if all(t in mapping for t in check[0]):
            segments = check[1]
            # print(segments)
            if segments[3] == 'from':
                cdiff = [int(x) for x in segments[2].split(',')]
                coords = (mapping[segments[4]][0] + cdiff[0], mapping[segments[4]][1] + cdiff[1])
                mapping[segments[0]] = coords
            elif segments[2] == 'between':
                c1 = mapping[segments[3]]
                c2 = mapping[segments[5]]
                coords = ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
                mapping[segments[0]] = coords
        else: items.append(check)

    print(mapping)
    print(mapping["SHOVEL"])
    print(f"{mapping['SHOVEL'][0]},{mapping['SHOVEL'][1]}")






def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1]
        # print(data)

    # BDVK is -112,+71 from X
    # X is +112,-71 from BDVK
    # data.append("X is +112,-71 from BDVK")

    mapping = {}
    items = []

    dists = {}
    chains = []
    matches = []

    tracked = set()

    for line in data:
        segments = line.split(' ')

        if segments[2] == 'between':
            s = [segments[3], segments[0], segments[5]]
            ms = [c for c in chains if len(set(s).intersection(set(c))) == 2]
            if len(ms) > 0:
                # print(ms)
                matches.append((s, ms[0]))
            chains.append(s)

    def checkchain(l, rp):
        for r in [rp, rp[::-1]]:
            if l[0] == r[0] and (l[1] == r[1] or l[2] == r[2]):
                return True
            if (l[0] == r[0] or l[1] == r[1]) and l[2] == r[2]:
                return True
        return False

    dupes = {}
    def dup(x):
        if x in dupes:
            dupes[x]
        return x

    # print(matches)
    for m in matches:
        l, r = m
        ld = next(a for a in l if a not in r)
        rd = next(b for b in r if b not in l)
        # print(ld, rd)
        if (not checkchain(l, r)):
            print("err", ld, rd, m)
            return

        # items.append(([ld, rd], [ld, "is", "+0,-0", "from", rd]))
        dupes[rd] = ld
        # dupes[dup(rd)] = dup(ld)

        # dupes[ld] = ld

    print(dupes)
    print(len(dupes))
    # return

    for line in data:
        segments = line.split(' ')
        # print(segments)
        if segments[2] == 'at':
            coords = [int(x) for x in segments[3].split(',')]
            mapping[dup(segments[0])] = coords
        elif segments[3] == 'from':
            prechunk = (dup(segments[4]), dup(segments[0]))
            chunk = (prechunk, segments)
            if prechunk not in tracked:
                tracked.add(prechunk)
                items.append(chunk)
            cdiff = [int(x) for x in segments[2].split(',')]
            dists[(dup(segments[0]),dup(segments[4]))] = cdiff
            dists[(dup(segments[4]),dup(segments[0]))] = (-cdiff[0], -cdiff[1])
            # invcoords = [-int(x) for x in segments[2].split(',')]
            # inverse = ([segments[0]], [segments[4], segments[1], f"{invcoords[0]},{invcoords[1]}", segments[3], segments[0]])
            # items.append(inverse)
        elif segments[2] == 'between':
            prechunk = (dup(segments[3]), dup(segments[5]), dup(segments[0]))
            chunk = (prechunk, segments)
            if prechunk not in tracked:
                tracked.add(prechunk)
            items.append(chunk)

            # s = [segments[3], segments[0], segments[5]]
            # ms = [c for c in chains if len(set(s).intersection(set(c))) == 2]
            # if len(ms) > 0:
            #     # print(ms)
            #     matches.append((s, ms[0]))
            # chains.append(s)
            #
            # matches = [c for c in chains if len(s.intersection(c)) > 1]
            # if len(matches) > 0:
            #     for match in matches:
            #         ns = s.union(match)
            #         chains.remove(match)
            #         chains.append(ns)
            # else:
            #     chains.append(s)
    # print(len([c for c in chains if len(c) > 3]))
    # print([len(c) for c in chains if len(c) > 3])
    # return



    # print(items)
    # print(dists)
    # return
    while len(items) > 0 and "X" not in mapping:
        print(len(items))
        check = items.pop(0)
        # print(check)
        known = [t for t in check[0] if t in mapping]
        unknown = [t for t in check[0] if t not in mapping]
#         if len(items) == 517 and len(known) == 1 and len(unknown) == 2:
#             if (unknown[0], unknown[1]) in dists:
#                 print("yes")
#                 return
# #             print(dists)
# #             print(known, unknown, check, dists[(unknown[0], unknown[1])])
# #
# #
# #
# #             return
        # if len(items) < 518:
        #     # print(items)
        #     for line in items:
        #         print(line)
        #     return

        discoverable = len(known) == 1 and len(unknown) == 2 and (unknown[0],unknown[1]) in dists
        # print(known, check[0])
        if len(known) == len(check[0]) - 1 or discoverable:
            segments = check[1]
            # print(segments)
            if segments[3] == 'from':
                if segments[0] in known:
                    cdiff = [int(x) for x in segments[2].split(',')]
                    coords = (mapping[segments[0]][0] - cdiff[0], mapping[segments[0]][1] - cdiff[1])
                    mapping[segments[4]] = coords
                else:
                    cdiff = [int(x) for x in segments[2].split(',')]
                    coords = (mapping[segments[4]][0] + cdiff[0], mapping[segments[4]][1] + cdiff[1])
                    mapping[segments[0]] = coords
            elif segments[2] == 'between':
                if discoverable:
                    if segments[0] in known:
                        mid = mapping[segments[0]]
                        dist = dists[(segments[3], segments[5])]
                        c1 = (mid[0] - dist[0] // 2, mid[1] - dist[1] // 2)
                        c2 = (mid[0] + dist[0] // 2, mid[1] + dist[1] // 2)
                        mapping[segments[3]] = c1
                        mapping[segments[5]] = c2
                    elif segments[3] in known:
                        c1 = mapping[segments[3]]
                        dist = dists[(segments[0], segments[5])]
                        c2 = (c1[0] + dist[0] * 2, c1[1] + dist[1] * 2)
                        mid = (c1[0] + dist[0], c1[1] + dist[1])
                        mapping[segments[0]] = mid
                        mapping[segments[5]] = c2
                    else:
                        c2 = mapping[segments[5]]
                        dist = dists[(segments[0], segments[3])]
                        c1 = (c2[0] - dist[0] * 2, c2[1] - dist[1] * 2)
                        mid = (c1[0] + dist[0], c1[1] + dist[1])
                        mapping[segments[3]] = c1
                        mapping[segments[0]] = mid
                elif segments[0] in known:
                    if segments[3] in known:
                        c1 = mapping[segments[3]]
                        mid = mapping[segments[0]]
                        coords = ((mid[0] - c1[0] + mid[0]), (mid[1] - c1[1] + mid[0]))
                        mapping[segments[5]] = coords
                    else:
                        mid = mapping[segments[0]]
                        c2 = mapping[segments[5]]
                        coords = ((mid[0] - c2[0] + mid[0]), (mid[1] - c2[1] + mid[1]))
                        mapping[segments[3]] = coords
                else:
                    c1 = mapping[segments[3]]
                    c2 = mapping[segments[5]]
                    coords = ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
                    mapping[segments[0]] = coords
        else: items.append(check)



    # for item in items:
    #     print(item)
    #     known = [t for t in item[0] if t in mapping]
    #     print(known)

    # print()
    # print(len(items))
    # print(mapping)
    # print(mapping["X"])
    # print(f"X: {mapping['X'][0]},{mapping['X'][1]}")






def part2b(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1]
        # print(data)

    # mapping = {}
    locations = {}
    dists = {}
    relations = {}
    # needed = {}
    rules = {}


    for line in data:
        segments = line.split(' ')
        # print(segments)
        if segments[2] == 'at':
            coords = [int(x) for x in segments[3].split(',')]
            locations[segments[0]] = coords
        elif segments[3] == 'from':
            chunk = ([segments[4], segments[0]], segments)
            cdiff = [int(x) for x in segments[2].split(',')]
            dists[(segments[0],segments[4])] = cdiff
            dists[(segments[4],segments[0])] = (-cdiff[0], -cdiff[1])
            # needed[segments[0]] = [segments[4]]
            # needed[segments[4]] = [segments[0]]
            # items.append(chunk)
            # cdiff = [int(x) for x in segments[2].split(',')]
            # dists[(segments[0],segments[4])] = cdiff
            # dists[(segments[4],segments[0])] = (-cdiff[0], -cdiff[1])
            relations.setdefault(segments[0], []).append([segments[0], segments[4]])
            relations.setdefault(segments[4], []).append([segments[0], segments[4]])
        elif segments[2] == 'between':
            # chunk = ([segments[3], segments[5], segments[0]], segments)
            # needed[segments[0]] = [segments[3], segments[5]]
            # needed[segments[3]] = [segments[0], segments[5]]
            # needed[segments[5]] = [segments[0], segments[3]]
            relations.setdefault(segments[0], []).append([segments[3], segments[0], segments[5]])
            relations.setdefault(segments[3], []).append([segments[3], segments[0], segments[5]])
            relations.setdefault(segments[5], []).append([segments[3], segments[0], segments[5]])


            # items.append(chunk)

    xneeded = []
    # print(needed['X'])
    # for i in xneeded

    visited = set()
    def getpos(loc):
        visited.add(loc)
        if loc in locations:
            return locations[loc]
        for r in relations[loc]:
            print(r)
            if len(r) == 2:
                d = dists[(r[0],r[1])]
                re = None
                if loc[1] == r:
                    pos = getpos(r[0])
                    re = (pos[0]+d[0],pos[1]+d[1])
                else:
                    pos = getpos(r[1])
                    re = (pos[0]-d[0],pos[1]-d[1])

                locations[loc] = re
                return re
            # elif len(r) == 3:
            #     if loc[0] == r:
            #         if loc[1] in locations





    # print(recurse('X'))

    # visited = set()
    # def recurse(tocheck):
    #     print("recurse", tocheck)
    #     visited.add(tocheck)
    #     ts = needed[tocheck]
    #     print(ts)
    #     for t in ts:
    #         if t in known:
    #             print(f"{t} is known")
    #             return
    #         if t in visited:
    #             continue
    #         recurse(t)
    # recurse('X')
    # print(visited)


def part2c(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1]
        # print(data)

    # BDVK is -112,+71 from X
    # X is +112,-71 from BDVK
    # data.append("X is +112,-71 from BDVK")

    mapping = {}
    items = []

    dists = {}
    chains = []

    # problem = Problem()

    for line in data:
        segments = line.split(' ')
        # print(segments)
        if segments[2] == 'at':
            coords = [int(x) for x in segments[3].split(',')]
            mapping[segments[0]] = coords
            # problem.addVariable(segments[0]+'y', [coords[0]])
            # problem.addVariable(segments[0]+'x', [coords[1]])
        elif segments[3] == 'from':
            chunk = ([segments[4], segments[0]], segments)
            items.append(chunk)
            cdiff = [int(x) for x in segments[2].split(',')]
            dists[(segments[0],segments[4])] = cdiff
            dists[(segments[4],segments[0])] = (-cdiff[0], -cdiff[1])
            # invcoords = [-int(x) for x in segments[2].split(',')]
            # inverse = ([segments[0]], [segments[4], segments[1], f"{invcoords[0]},{invcoords[1]}", segments[3], segments[0]])
            # items.append(inverse)
        elif segments[2] == 'between':
            chunk = ([segments[3], segments[5], segments[0]], segments)
            items.append(chunk)
            s = {segments[0], segments[3], segments[5]}
            matches = [c for c in chains if len(s.intersection(c)) > 1]
            if len(matches) > 0:
                for match in matches:
                    ns = s.union(match)
                    chains.remove(match)
                    chains.append(ns)
            else:
                chains.append(s)


def part2d(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1]
        # print(data)

    # BDVK is -112,+71 from X
    # X is +112,-71 from BDVK
    # data.append("X is +112,-71 from BDVK")

    vars = {}

    def xy(v):
        return (f"x{v}",f"y{v}")
    def makevars(v):
        x, y = xy(v)
        xr = z3.Real(x)
        yr = z3.Real(y)
        vars[v] = (xr, yr)
        return (xr, yr)

    s = z3.Solver()

    for line in data:
        segments = line.split(' ')
        # print(segments)
        if segments[2] == 'at':
            coords = [int(x) for x in segments[3].split(',')]
            xv, yv = vars[segments[0]] if segments[0] in vars else makevars(segments[0])
            s.add(yv == coords[0])
            s.add(xv == coords[1])
        elif segments[3] == 'from':
            xl, yl = vars[segments[0]] if segments[0] in vars else makevars(segments[0])
            xr, yr = vars[segments[4]] if segments[4] in vars else makevars(segments[4])
            cdiff = [int(x) for x in segments[2].split(',')]
            s.add(xr + cdiff[1] == xl)
            s.add(yr + cdiff[0] == yl)
        elif segments[2] == 'between':
            xl, yl = vars[segments[3]] if segments[3] in vars else makevars(segments[3])
            xm, ym = vars[segments[0]] if segments[0] in vars else makevars(segments[0])
            xr, yr = vars[segments[5]] if segments[5] in vars else makevars(segments[5])

            s.add(xm - xl == xr - xm)
            s.add(ym - yl == yr - ym)

    if s.check() == z3.sat:
        model = s.model()

        print(model.eval(vars['X'][1]))
        print(model.eval(vars['X'][0]))





if __name__ == "__main__":
    day = '07'
    # part1(day)
    # part2(day)
    # part2b(day)
    # part2c(day)
    part2d(day)

    print("done")
