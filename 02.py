




def part1():
    print("part 1")
    with open('02.txt', 'r') as file:
      data = file.read()
      print(data)

    path = 'roygbvroygbv'
    #       -1--3-----5
    #       -1--4-----10
    ind = 0

    steps = 0

    for c in data:
        # print(c)
        # print(path[ind+1:])
        next = path[ind+1:].find(c)+1
        # print(next)
        # print(ind)
        ind = (ind + next) % 6
        # print(ind)

        steps += next
        # print(steps)
        # print()

    print(steps)

def part2():
    print("part 2")
    with open('02.txt', 'r') as file:
      data = file.read()[:-1]
      print(data)

    # counts = { 'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0 }
    # for c in data:
    #     counts[c] += 1
    # print(counts)

    order = 'rvbgyo'

    data = sorted(data, key=order.find)
    # print(data)

    path = 'roygbvroygbv'
    #       -1--3-----5
    #       -1--4-----10
    ind = 0

    steps = 0

    for c in data:
        # print(c)
        # print(path[ind+1:])
        next = path[ind+1:].find(c)+1
        # print(next)
        # print(ind)
        ind = (ind + next) % 6
        # print(ind)

        steps += next
        # print(steps)
        # print()

    print(steps)


if __name__ == "__main__":
    # part1()
    part2()
