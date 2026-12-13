

def part1(day):
    print("part 1")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')
        print(data)

    acc = 2026
    for l in data[:-1]:
        func = l.split(' ')
        print(func)
        if len(func) > 5:
            cond = func[-2]
            if cond == '<':
                if not acc < int(func[-1]): continue
            else:
                if not acc > int(func[-1]): continue
        op = func[3]
        l = acc if func[2] == 'acc' else int(func[2])
        r = acc if func[4] == 'acc' else int(func[4])
        if op == '+':
            acc = l + r
        else:
            acc = l - r

    print(acc)




def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')[:-1][::-1]
        print(data)

    acc = 2026
    def re(curr) -> set:
        def undo(curr: int, op:str, l:str, r:str) -> int:
            # curr = l op r
            if l == 'acc':
                if op == '+':
                    return curr - int(r)
                else:
                    return curr + int(r)
            else: # r == 'acc':
                if op == '+':
                    return curr - int(l)
                else:
                    return -1 * (curr - int(l))

        reachable = {curr}
        for i, line in enumerate(data):
            print(i, len(reachable), line)
            func = line.split(' ')
            nextreach = set()
            for val in reachable:
                op = func[3]
                l = func[2]
                r = func[4]
                nacc = undo(val, op, l, r)

                if len(func) <= 5:
                    nextreach.add(nacc)
                else:
                    condop = func[-2]
                    if condop == '<':
                        if nacc < int(func[-1]):
                            nextreach.add(nacc)
                        if not val < int(func[-1]):
                            nextreach.add(val)
                    else:
                        if nacc > int(func[-1]):
                            nextreach.add(nacc)
                        if not val > int(func[-1]):
                            nextreach.add(val)
            if len(nextreach) == 0:
                return reachable
            reachable = nextreach

        return reachable

    def interval(curr) -> list:
        def undointerval(ival: tuple, op:str, l:str, r:str) -> tuple:
            # curr = l op r
            lo, hi = ival
            if l == 'acc':
                if op == '+':
                    return (lo - int(r), hi - int(r))
                else:
                    return (lo + int(r), hi + int(r))
            else: # r == 'acc':
                if op == '+':
                    return (lo - int(l), hi - int(l))
                else:
                    return (int(l) - hi, int(l) - lo)


        intervals = [(curr, curr)]
        for i, line in enumerate(data):
            print(i, len(intervals), line)
            func = line.split(' ')
            op = func[3]
            l = func[2]
            r = func[4]

            nintervals = []
            for ival in intervals:
                # print(ival)
                lo, hi = ival
                if len(func) <= 5:
                    nival = undointerval(ival, op, l, r)
                    nintervals.append(nival)
                else:
                    condop = func[-2]
                    limit = int(func[-1])
                    nlo, nhi = undointerval(ival, op, l, r)
                    if condop == '<':
                        if nlo < limit:
                            nintervals.append((nlo, min(nhi, limit-1)))
                        if hi >= limit:
                            nintervals.append((max(lo, limit), hi))
                    else:
                        if nhi > limit:
                            nintervals.append((max(nlo, limit+1), nhi))
                        if lo <= limit:
                            nintervals.append((lo, min(hi, limit)))
            if len(nintervals) < 1:
                return intervals

            nintervals.sort()
            intervals = [nintervals[0]]
            for lo, hi in nintervals[1:]:
                plo, phi = intervals[-1]
                if phi + 1 >= lo:
                    intervals[-1] = (plo, max(hi, phi))
                else:
                    intervals.append((lo, hi))


        return intervals

    intervals = interval(acc)
    # print(intervals)
    sum = 0
    for lo, hi in intervals:
        sum += hi - lo + 1

    print(sum)




if __name__ == "__main__":
    day = '11'
    # part1(day)
    part2(day)
    print("done")
