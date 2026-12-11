def getscore(table):
    score = 0
    scoremap = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    for y in range(len(table)):
        for x in range(len(table[0])):
            val = table[y][x]
            if val in scoremap:
                points = scoremap[val] * (y + 1 + 1000 * x)
                score += points
    return score

def part1(day):
    print("part 1")
    test = True
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        # print(data)
    table = [list(l) for l in data]
    # print(table)

    value = {}
    def getval(coord):
        if coord in value:
            return value[coord]
        return '#'

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    traces = all.difference({'#'})

    options: dict[tuple, set] = {}
    for y in range(len(table)):
        for x in range(len(table[0])):
            # print(y, x)
            value[(y, x)] = table[y][x]
            if table[y][x] == '.':
                options[(y, x)] = traces.copy()

    goup = {'|', 'L', 'J'}
    goright = {'-', 'F', 'L'}
    godown = {'|', 'F', '7'}
    goleft = {'-', '7', 'J'}

    dirs = {(-1, 0): goup, (0, 1): goright, (1, 0): godown, (0, -1): goleft}
    nodirs = {dir: all.difference(dirs[(-dir[0], -dir[1])]) for dir in dirs}

    found = True
    while found:
        found = False
        for y in range(len(table)):
            for x in range(len(table[0])):
                if getval((y, x)) != '.': continue

                for dir in dirs.keys():
                    # get next value
                    check = getval((y+dir[0], x+dir[1]))
                    if check in nodirs[dir]:
                        options[(y, x)].difference_update(dirs[dir])
                    elif check in dirs[(-dir[0], -dir[1])]:
                        options[(y, x)].intersection_update(dirs[dir])

                if len(options[(y, x)]) == 1:
                    found = True
                    val = options[(y, x)].pop()
                    value[(y, x)] = val
                    table[y][x] = val

    print('table')
    for l in table:
        print(''.join(l))

    score = getscore(table)
    print(score)

    # return table, options

def inbadloop(table, coord):
    # print('isvalid')
    # for l in table:
    #     print(''.join(l))
    # knowntrace = (int(0), int(0))
    visited = {coord}

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    goup = {'|', 'L', 'J'}
    goright = {'-', 'F', 'L'}
    godown = {'|', 'F', '7'}
    goleft = {'-', '7', 'J'}

    dirs = {(-1, 0): goup, (0, 1): goright, (1, 0): godown, (0, -1): goleft}
    nodirs = {dir: all.difference(dirs[(-dir[0], -dir[1])]) for dir in dirs}

    steps = [coord]
    while len(steps) > 0:
        step = steps.pop(0)
        sym = table[step[0]][step[1]]
        tocheck = [d for d in dirs if sym in dirs[d]]
        for d in tocheck:
            ncoord = (step[0] + d[0], step[1] + d[1])
            if ncoord in visited: continue
            nsym = table[ncoord[0]][ncoord[1]]
            if nsym == '.':
                return False
            if nsym not in dirs[(-d[0], -d[1])]:
                return True
            visited.add(ncoord)
            steps.append(ncoord)

    numbroken = sum(r.count('#') for r in table)
    return numbroken + len(visited) < len(table) * len(table[0])

def trysolve(options, table):
    value = {}
    for y in range(len(table)):
        for x in range(len(table[0])):
            value[(y, x)] = table[y][x]
    def getval(coord):
        if coord in value:
            return value[coord]
        return '#'

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    goup = {'|', 'L', 'J'}
    goright = {'-', 'F', 'L'}
    godown = {'|', 'F', '7'}
    goleft = {'-', '7', 'J'}

    dirs = {(-1, 0): goup, (0, 1): goright, (1, 0): godown, (0, -1): goleft}
    nodirs = {dir: all.difference(dirs[(-dir[0], -dir[1])]) for dir in dirs}

    found = True
    while found:
        found = False
        for y in range(len(table)):
            for x in range(len(table[0])):
                if getval((y, x)) != '.': continue
                if (y, x) == (1, 7):
                    print('te', options[(1, 7)])

                for dir in dirs.keys():
                    # get next value
                    check = getval((y+dir[0], x+dir[1]))
                    if check in nodirs[dir]:
                        options[(y, x)].difference_update(dirs[dir])
                    elif check in dirs[(-dir[0], -dir[1])]:
                        options[(y, x)].intersection_update(dirs[dir])

                if len(options[(y, x)]) == 1:
                    found = True
                    val = options[(y, x)].pop()
                    # options.pop((y,x))
                    value[(y, x)] = val
                    table[y][x] = val
                    if inbadloop(table, (y, x)):
                        return (options, table, True)
    return (options, table, False)

def isvalid(table):
    # print('isvalid')
    # for l in table:
    #     print(''.join(l))
    knowntrace = (int(0), int(0))
    visited = {knowntrace}

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    goup = {'|', 'L', 'J'}
    goright = {'-', 'F', 'L'}
    godown = {'|', 'F', '7'}
    goleft = {'-', '7', 'J'}

    dirs = {(-1, 0): goup, (0, 1): goright, (1, 0): godown, (0, -1): goleft}
    nodirs = {dir: all.difference(dirs[(-dir[0], -dir[1])]) for dir in dirs}

    steps = [knowntrace]
    while len(steps) > 0:
        step = steps.pop(0)
        sym = table[step[0]][step[1]]
        tocheck = [d for d in dirs if sym in dirs[d]]
        for d in tocheck:
            ncoord = (step[0] + d[0], step[1] + d[1])
            if ncoord in visited: continue
            nsym = table[ncoord[0]][ncoord[1]]
            if nsym not in dirs[(-d[0], -d[1])]:
                return False
            visited.add(ncoord)
            steps.append(ncoord)

    numbroken = sum(r.count('#') for r in table)

    return numbroken + len(visited) >= len(table) * len(table[0])

def removesmallloops(options, table):
    for y in range(len(table)-1):
        for x in range(len(table[0])-1):
            if [table[y][x] == 'F', table[y][x+1] == '7', table[y+1][x] == 'L', table[y+1][x+1] == 'J'].count(True) != 2:
                continue
            if table[y][x] == 'F' and table[y][x+1] == '7':
                options[(y+1,x)].discard('L')
                options[(y+1,x+1)].discard('J')
            elif table[y+1][x] == 'L' and table[y+1][x+1] == 'J':
                options[(y,x)].discard('F')
                options[(y,x+1)].discard('7')
            elif table[y][x] == 'F' and table[y+1][x] == 'L':
                options[(y,x+1)].discard('7')
                options[(y+1,x+1)].discard('J')
            elif table[y][x+1] == '7' and table[y+1][x+1] == 'J':
                options[(y,x)].discard('F')
                options[(y+1,x)].discard('L')

    return options, table

def removethinloops(options, table):
    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    goup = {'|', 'L', 'J'}
    goright = {'-', 'F', 'L'}
    godown = {'|', 'F', '7'}
    goleft = {'-', '7', 'J'}

    dirs = {(-1, 0): goup, (0, 1): goright, (1, 0): godown, (0, -1): goleft}
    nodirs = {dir: all.difference(dirs[(-dir[0], -dir[1])]) for dir in dirs}

    for y in range(len(table)):
        for x in range(len(table[0])):
            if x < len(table[0]) and table[y][x] == 'F' and table[y][x+1] == '7':
                for ny in range(y+1,len(table)):
                    if table[ny][x] == '|' and table[ny][x+1] == '|': continue
                    if table[ny][x] == '.' and table[ny][x+1] == '.':
                        options[(ny,x)].discard('L')
                        options[(ny,x+1)].discard('J')
                    break
            elif x < len(table[0]) and table[y][x] == 'L' and table[y][x+1] == 'J':
                for ny in range(y-1,-1,-1):
                    if table[ny][x] == '|' and table[ny][x+1] == '|': continue
                    if table[ny][x] == '.' and table[ny][x+1] == '.':
                        options[(ny,x)].discard('F')
                        options[(ny,x+1)].discard('7')
                    break
            elif y < len(table) and table[y][x] == 'F' and table[y+1][x] == 'L':
                for nx in range(x+1,len(table[0])):
                    if table[y][nx] == '-' and table[y+1][nx] == '-': continue
                    if table[y][nx] == '.' and table[y+1][nx] == '.':
                        options[(y,nx)].discard('7')
                        options[(y+1,nx)].discard('J')
                    break
            elif y < len(table) and table[y][x] == '7' and table[y+1][x] == 'J':
                for nx in range(x-1,-1,-1):
                    if table[y][nx] == '-' and table[y+1][nx] == '-': continue
                    if table[y][nx] == '.' and table[y+1][nx] == '.':
                        options[(y,nx)].discard('F')
                        options[(y+1,nx)].discard('L')
                    break

    return options, table


def recurse(options: dict[tuple, set], table):
    numunk = sum(r.count('.') for r in table)
    # print(numunk)
    if numunk == 0:
        iv = isvalid(table)
        print('found match', iv)
        return (iv, table, options)

    totest = [o for o, i in options.items() if len(i) > 0 and table[o[0]][o[1]] == '.']
    print(len(totest))
    if len(totest) == 0:
        # print('nothing to test')
        return (False, table, options)
    test = min(totest, key=lambda coord: len(options[coord]))
    assumptions = list(options[test])
    for a in assumptions:
        noptions = {coord: choices.copy() for coord, choices in options.items()}
        ntable = [row.copy() for row in table]
        noptions[test] = {a}
        ntable[test[0]][test[1]] = a
        noptions, ntable, badloop = trysolve(noptions, ntable)
        if badloop:
            options[test].remove(a)
            continue
        noptions, ntable = removesmallloops(noptions, ntable)
        noptions, ntable, badloop = trysolve(noptions, ntable)
        if badloop:
            options[test].remove(a)
            continue
        noptions, ntable = removethinloops(noptions, ntable)
        unsolvable = False
        for y in range(len(table)):
            for x in range(len(table[0])):
                if ntable[y][x] == '.' and len(noptions[(y, x)]) == 0:
                    unsolvable = True
        if unsolvable:
            options[test].remove(a)
            continue
        nnumunk = sum(r.count('.') for r in ntable)
        if nnumunk == numunk:
            continue
        res = recurse(noptions, ntable)
        if res[0]: return res
        else:
            options[test].remove(a)

    # print('no match')
    return (False, table, options)

def part2(table):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        # print(data)
    table = [list(l) for l in data]
    # print(table)

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    traces = all.difference({'#'})

    options: dict[tuple, set] = {}
    for y in range(len(table)):
        for x in range(len(table[0])):
            if table[y][x] == '.':
                options[(y, x)] = traces.copy()
            else:
                options[(y, x)] = set()

    noptions = {coord: choices.copy() for coord, choices in options.items()}
    ntable = [row.copy() for row in table]
    options, table, badloop = trysolve(noptions, ntable)
    # print(options)
    print('table')
    for l in table:
        print(''.join(l))

    totest = [o for o, i in options.items() if len(i) > 0]
    print(len(totest))


    result = recurse(options, table)

    print(result[0])
    table = result[1]

    print('table')
    for l in table:
        print(''.join(l))

    score = getscore(table)
    print(score)


def part2b(table):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        # print(data)
    table = [list(l) for l in data]
    # print(table)

    all = {'#', '|', '-', 'F', '7', 'L', 'J'}
    traces = all.difference({'#'})

    options: dict[tuple, set] = {}
    for y in range(len(table)):
        for x in range(len(table[0])):
            if table[y][x] == '.':
                options[(y, x)] = traces.copy()
            else:
                options[(y, x)] = set()

    noptions = {coord: choices.copy() for coord, choices in options.items()}
    ntable = [row.copy() for row in table]
    options, table, _badloop = trysolve(noptions, ntable)
    totest = len([o for o, i in options.items() if len(i) > 0])
    numunk = sum(r.count('.') for r in table)
    print('table', numunk)

    for l in table:
        print(''.join(l))

    ntotest = 2000
    while numunk < ntotest:
        options, table = removesmallloops(options, table)
        options, table, _badloop = trysolve(options, table)
        ntotest = numunk
        numunk = sum(r.count('.') for r in table)
        print(numunk)
        options, table = removethinloops(options, table)
        options, table, _badloop = trysolve(options, table)
        ntotest = numunk
        numunk = sum(r.count('.') for r in table)
        print('simple', numunk, ntotest)


    # print(options)
    print('table')
    for l in table:
        print(''.join(l))
    # return

    totest = [o for o, i in options.items() if len(i) > 0]
    print(len(totest))



    result = recurse(options, table)

    print(result[0])
    table = result[1]

    print('table')
    for l in table:
        print(''.join(l))

    score = getscore(table)
    print(score)




if __name__ == "__main__":
    day = '09'
    # part1(day)
    # part2(day)
    part2b(day)

    print("done")
