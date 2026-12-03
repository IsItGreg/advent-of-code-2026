
def part1():
    print("part 1")
    with open('01.txt', 'r') as file:
      data = file.read()
      lines = data.split('\n')[:-1]

    # print(lines)

    counts = {}

    for line in lines:
        val = int(line)
        # print(val)

        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1

    # print(counts)
    # print(list(counts.keys()))
    vals = list(counts.keys())
    sorted_vals = sorted(vals, key=counts.__getitem__, reverse=True)
    print(sorted_vals[:3])
    print(sorted_vals[0] * sorted_vals[1] * sorted_vals[2])

def part2():
    print("part 1")
    with open('01.txt', 'r') as file:
      data = file.read()
      lines = data.split('\n')[:-1]

    # print(lines)

    counts = {}

    for line in lines:
        val = int(line)
        # print(val)

        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1

    # print(counts)
    # print(list(counts.keys()))
    vals = list(counts.keys())
    sorted_vals = sorted(vals, key=counts.__getitem__, reverse=False)
    print(sorted_vals[:3])
    print(sorted_vals[0] * sorted_vals[1] * sorted_vals[2])



if __name__ == "__main__":
    part1()
    part2()
