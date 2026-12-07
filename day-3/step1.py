def solve(input: str) -> int:
    map = input.split("\n")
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
                        result += 1
    return result
