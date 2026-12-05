def part1():
    print("part 1")
    with open('03.txt', 'r') as file:
        data = file.read().split()
        # print(data)
    # print(data[2][3])
    maxy = len(data)
    maxx = len(data[0])
    print(maxy, maxx)

    squares = 0

    indy = 0
    while indy < maxy:
        indx = 0
        while indx < maxx:
            if data[indy][indx] != '#':
                indx += 1
                continue
            # print(data[indy][indx], indy, indx)

            max_square_size = min(maxy - indy, maxx - indx)
            # print(max_square_size)
            for i in range(1, max_square_size):
                # print(i)
                valid_square = (
                    data[indy][indx] == '#' and
                    data[indy][indx + i] == '#' and
                    data[indy + i][indx] == '#' and
                    data[indy + i][indx + i] == '#' )
                # print(valid_square)
                if valid_square:
                    squares += 1

            indx += 1
        indy += 1

    print(squares)



def part2():
    print("part 2")
    with open('03.txt', 'r') as file:
        data = file.read().split()
        print(data)
    maxy = len(data)
    maxx = len(data[0])
    print(maxy, maxx)

    squares = 0

    indy = 0
    while indy < maxy:
        indx = 0
        while indx < maxx:
            if data[indy][indx] != '#':
                indx += 1
                continue

            max_square_size = max(maxy - indy, maxx - indx)

            cornery = 0
            while cornery < max_square_size:
                cornerx = 1
                while cornerx < max_square_size:
                    secondy = indy + cornery
                    secondx = indx + cornerx
                    if secondy >= maxy or secondx >= maxx or secondy < 0 or secondx < 0:
                        cornerx += 1
                        continue

                    thirdy = secondy + cornerx
                    thirdx = secondx - cornery
                    if thirdy >= maxy or thirdx >= maxx or thirdy < 0 or thirdx < 0:
                        cornerx += 1
                        continue

                    fourthy = thirdy - cornery
                    fourthx = thirdx - cornerx
                    if fourthy >= maxy or fourthx >= maxx or fourthy < 0 or fourthx < 0:
                        cornerx += 1
                        continue

                    valid_square = (
                        data[indy][indx] == '#' and
                        data[secondy][secondx] == '#' and
                        data[thirdy][thirdx] == '#' and
                        data[fourthy][fourthx] == '#' )

                    if valid_square:
                        squares += 1
                        print('valid', indy, indx, secondy, secondx)
                    cornerx += 1
                cornery += 1

            indx += 1
        indy += 1

    print(squares)




if __name__ == "__main__":
    # part1()
    part2()
