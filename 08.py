

def part1(day):
    print("part 1")
    test = True
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')
        print(data)
    seed = data[0].split(' ')[1]
    start = int(data[1].split(' ')[2])
    length = int(data[2].split(' ')[2])
    print(seed, start, length)

    step = 0
    extended = ""+seed
    while len(extended) < start + length:
        segment = extended[step:step+step+1]
        print(step, segment)
        extended += "".join(reversed(segment))
        print(extended)
        step += 1

    print()
    print(extended)
    print(extended[start-1:start+length-1])



def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split('\n')
        print(data)
    seed = data[0].split(' ')[1]
    start = int(data[1].split(' ')[2]) + 100000000000000
    length = int(data[2].split(' ')[2])
    print(seed, start, length)

    flipped = False
    while True:
        step = 0
        extlength = len(seed)
        while extlength < start + length:
            extlength += step
            if extlength > start + length:
                # segment = extended[step:step+step+1]
                print(step, step+step+1)
            step += 1
        print(step)
        print(extlength)
        if extlength - step < start:
            strend = start + length
            dtoend = extlength - strend
            segstart = step
            pwstart = segstart + dtoend
            flipped = not flipped
            start = pwstart
        else:
            print(seed, start, length, flipped)
            break



    step = 0
    extended = ""+seed
    while len(extended) < start + length:
        segment = extended[step:step+step+1]
        # print(step, segment)
        extended += "".join(reversed(segment))
        # print(extended)
        step += 1

    print()
    print(extended)
    print(extended[start-1:start+length-1])
    pw = extended[start-1:start+length-1][::-1 if flipped else 1]


    print(pw)

if __name__ == "__main__":
    day = '08'
    # part1(day)
    part2(day)
    print("done")
