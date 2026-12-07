def solve(inp: str) -> int:
    wp = "roygbv"
    weights = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
    input = sorted(inp, key=lambda ch: weights[ch])
    wp_len = len(wp)
    result = 0
    cursor = 0
    index  = 1

    while(True):
        result += 1
        if wp[index] == input[cursor]:
            if cursor == len(input) - 1:
                break
            else:
                cursor += 1
        
        index  += 1
        if index == wp_len:
            index = 0


    return result

