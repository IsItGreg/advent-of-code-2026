def shortest_seq(s):
    chars = set(s)
    chars.discard('?')
    min_sub_len = len(chars)
    if (min_sub_len == 0): return 1
    while min_sub_len < len(s) + 1:
        substring = list(s[0:min_sub_len])
        j = 0
        valid_substring = True
        while j < len(s) and valid_substring:
            print(s[j:j+len(substring)])
            segment = s[j:j+len(substring)]

            for k, c in enumerate(segment):
                if c == substring[k] or c == '?': continue
                if substring[k] == '?':
                    substring[k] = c
                    continue
                valid_substring = False
                break

            j += len(substring)
        print(min_sub_len, substring)

        if valid_substring:
            break
        min_sub_len += 1

    return min_sub_len

def part1():
    print("part 1")
    with open('04.txt', 'r') as file:
        data = file.read().split()
        print(data)

    total = 0
    for code in data:
        code_seq = shortest_seq(code)
        print(code_seq)
        total += code_seq
    print(total)





def part2():
    print("part 2")
    with open('04.txt', 'r') as file:
        data = file.read().replace('\n','').strip()
        print(data)

    print(shortest_seq(data))





if __name__ == "__main__":
    part1()
    part2()
