

def part1(day):
    print("part 1")
    test = True
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)







def part2(day):
    print("part 2")
    test = True
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)







if __name__ == "__main__":
    day = '00'
    part1(day)
    part2(day)
    print("done")
