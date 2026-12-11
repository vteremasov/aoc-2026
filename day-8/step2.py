def nth_symbol(seed: str, steps: int, n: int) -> str:
    lengths = [len(seed)]

    for k in range(1, steps + 1):
        old_length = lengths[-1]
        chunk_length = min(k, max(0, old_length - (k - 1)))
        lengths.append(old_length + chunk_length)

    for k in range(steps, 0, -1):
        old_length = lengths[k - 1]
        chunk_length = lengths[k] - old_length

        if n >= old_length:
            offset = n - old_length
            n = (k - 1) + chunk_length - 1 - offset

    return seed[n]


def solve(input: str) -> str:
    lines = input.split('\n')
    seed = lines[0][6:len(lines[0])]
    position = int(lines[1][16:len(lines[1])]) + 100000000000000
    le = int(lines[2][17:len(lines[2])])

    sum = 0
    steps = 1

    while sum < position:
        sum += steps
        steps += 1

    print("sum: ", sum, "pos: ", position, "steps: ", steps)

    return ''.join(nth_symbol(seed, steps, pos - 1) for pos in range(position, position + le))

