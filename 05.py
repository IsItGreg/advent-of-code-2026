

def match_button(value, button):
    if (button[0] == '*'):
        toret = value * int(button[1])
        return toret if toret < 10000 else value
    elif (button[0] == '/'):
        return value // int(button[1])
    elif ('->' in button):
        nums = list(str(value))
        new_nums = [button[3] if x == button[0] else x for x in nums]
        return int(''.join(new_nums))
    elif button == 'oct':
        digs = []
        while value > 0:
            digs.append(str(value % 8))
            value //= 8
        digs.reverse()
        toret =  int(''.join(digs)) if len(digs) > 0 else 0
        return toret if toret < 10000 else value
    elif button == 'bksp':
        nums = list(str(value))
        if (len(nums) > 0):
            nums.pop()
        return int(''.join(nums)) if len(nums) > 0 else 0
    else:
        nums = list(str(value))
        nums.append(button)
        toret =  int(''.join(nums))
        return toret if toret < 10000 else value


def part1(day):
    print("part 1")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)

    buttons = [x.replace('[', '').replace(']', '') for x in data]
    print(buttons)

    results = {0}

    init = 0
    for b1 in buttons:
        print(init, b1)
        val = match_button(init, b1)
        print(val)
        # if val in results: continue # why is this causing an issue
        results.add(val)
        for b2 in buttons:
            val2 = match_button(val, b2)
            # if val2 in results: continue
            results.add(val2)
            for b3 in buttons:
                val3 = match_button(val2, b3)
                results.add(val3)

    print(results)
    print(sum(results))


def part2(day):
    print("part 2")
    test = False
    with open(f"{day}{'x' if test else ''}.txt", 'r') as file:
        data = file.read().split()
        print(data)

    buttons = [x.replace('[', '').replace(']', '') for x in data]
    print(buttons)

    results = {0}

    next_vals = {match_button(0, b) for b in buttons}
    vals_to_try = next_vals.difference(results)
    results.update(next_vals)
    while len(vals_to_try) > 0:
        val = vals_to_try.pop()
        next_vals = {match_button(val, b) for b in buttons}
        vals_to_try.update(next_vals.difference(results))
        results.update(next_vals)
        # print(vals_to_try)

    # print(rec(0, results))
    print('out')

    print(results)
    print(sum(results))


if __name__ == "__main__":
    day = '05'
    # part1(day)
    part2(day)
    print("done")
