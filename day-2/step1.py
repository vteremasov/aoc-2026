def solve(input: str) -> int:
    wp = "roygbv"
    wp_len = len(wp)
    result = 0
    cursor = 0
    index  = 0

    while(True):
        if wp[index] == input[cursor]:
            if cursor == len(input) - 1:
                break
            else:
                cursor += 1
        
        result += 1
        index  += 1
        if index == wp_len:
            index = 0


    return result

