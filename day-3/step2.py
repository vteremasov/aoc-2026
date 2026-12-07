def print_m(map, a, b, c, d):
    nm = []
    for r in map:
        nm.append(list(r))

    nm[a[0]][a[1]] = 'O'
    nm[b[0]][b[1]] = 'O'
    nm[c[0]][c[1]] = 'O'
    nm[d[0]][d[1]] = 'O'
    for r in nm:
        print("".join(r))


def solve(input: str) -> int:
    map = input.split("\n")
    for m in map:
        print(m)
    result = 0
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == '#':
                down = i
                right = j
                while(down < len(map) - 1 and right < len(map[0]) - 1):
                    down+=1
                    right+=1
                    if map[down][right] == '#' and map[down-(down - i)][right] == '#' and map[down][right-(right - j)] == '#':
                        print_m(map, (i, j), (down, right), (down-(down-i), right), (down, right - (right - j)))
                        result += 1
    return result
