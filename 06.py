

def part1(day):
    print("part 1")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)

    mapping: dict[str, set[str]] = {}
    for line in data:
        left, right = line.split('-')
        right = right.split(',')
        print(left, right)
        if left in mapping:
            mapping[left].update(right)
        else:
            mapping[left] = set(right)
        for r in right:
            if r in mapping:
                mapping[r].add(left)
            else:
                mapping[r] = {left}

    print(mapping)

    # corners will only have two connections
    # sides will have 3
    # middle will have 4
    # delete corners and sides, then remove from next middle will leave looping pattern

    deleted = {}
    while len(mapping) > 1:
        keys = mapping.keys()
        new_del = [k for k in keys if mapping[k].difference_update(deleted) or len(mapping[k]) < 4]
        print(new_del)
        for key in new_del:
            mapping.pop(key)
        deleted = new_del
    print(mapping)



def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)
    # coords = { 1: (11,20), 2: (10,22), 3: (12,20) } if test else { 1: (47,30), 2: (29,59), 3: (56,35) }

    mapping: dict[str, set[str]] = {}
    for line in data:
        left, right = line.split('-')
        right = right.split(',')
        if left in mapping:
            mapping[left].update(right)
        else:
            mapping[left] = set(right)
        for r in right:
            if r in mapping:
                mapping[r].add(left)
            else:
                mapping[r] = {left}

    map_copy = {k: mapping[k].copy() for k in mapping }
    # print(map_copy)
    rings = []

    deleted = {}
    while len(mapping) > 1:
        keys = mapping.keys()
        new_del = [k for k in keys if mapping[k].difference_update(deleted) or len(mapping[k]) < 4]
        print(new_del)

        ring_raw = set(new_del.copy())
        corners = [k for k in ring_raw if len(mapping[k]) == 2]
        ring = []
        if len(rings) < 1:
            ring = [corners[0]]
            ring_raw.remove(ring[0])
        else:
            last_ring = rings[-1]
            tl = map_copy[last_ring[1]].intersection(ring_raw).pop()
            ring.append(tl)
            ring_raw.remove(tl)
            tl2 = map_copy[last_ring[2]].intersection(ring_raw).pop()
            ring.append(tl2)
            ring_raw.remove(tl2)

        while len(ring_raw) > 0:
            next = mapping[ring[-1]].intersection(ring_raw).pop()
            ring.append(next)
            ring_raw.remove(next)
        print(ring)
        rings.append(ring)

        print(corners)

        for key in new_del:
            mapping.pop(key)
        deleted = new_del

    print(rings)

    n = len(rings[0]) // 4 + 1
    table = [[0 for _ in range(n)] for _ in range(n)]
    for i, ring in enumerate(rings):
        # print(i, ring)
        for j, r in enumerate(ring):
            # print(j, r)
            l = len(ring) // 4
            ry, rx = 0, 0
            if j < len(ring) // 4:
                ry = i
                rx = j+i
            elif j < len(ring) // 2:
                ry = j-l+i
                rx = l+i
            elif j < len(ring) // 4 * 3:
                ry = l+i
                rx = i+3*l-j
            else:
                ry = i+4*l-j
                rx = i
            table[ry][rx]= r
            if(r in ["1", "2", "3", "2026"]):
                print(f"r: {r} at ({ry},{rx})")

    print()
    # for a in table:
    #     for b in a:
    #         print(b, end='')
    #     print()

def part2b():
    # from above
    # r: 1 at (13,36)
    # r: 2 at (31,7)
    # r: 3 at (4,31)
    # r: 2026 at (28,22)
    # targets: { 1: (47,30), 2: (29,59), 3: (56,35) }
    # looks like 180 rot plus translate

    r1 = (13, 36)
    r2 = (31, 7)
    r3 = (4, 31)
    r4 = (28, 22)
    def rot(r):
        y, x = r
        return (-y, -x)
    def shift(t1, o1, o2, o3, o4):
        ty, tx = t1
        o1y, o1x = o1
        dy = ty - o1y
        dx = tx - o1x
        return [(o1[0]+dy,o1[1]+dx), (o2[0]+dy,o2[1]+dx), (o3[0]+dy,o3[1]+dx), (o4[0]+dy,o4[1]+dx)]

    res = shift((47,30), rot(r1), rot(r2), rot(r3), rot(r4))
    print(res)







if __name__ == "__main__":
    day = '06'
    # part1(day)
    part2(day)
    part2b()
    print("done")
