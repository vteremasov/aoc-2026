

def solve(input: str) -> int:
    cache = {}
    for id in input.split("\n"):
        if id in cache:
            cache[id] += 1
        else:
            cache[id] = 1

    vals = sorted(cache.items(), key=lambda item: item[1])

    return int(vals[-1][0]) * int(vals[-2][0]) * int(vals[-3][0])

