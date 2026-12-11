def solve(input: str) -> str:
    lines = input.split('\n')
    seed = lines[0][6:len(lines[0])]
    position = int(lines[1][16:len(lines[1])])
    le = int(lines[2][17:len(lines[2])])

    alp = seed
    step = 1

    while len(alp) < (position + 1):
        tail = alp[step - 1:(step*2) - 1]
        alp = alp + "".join(reversed(tail))
        step += 1


    return alp[position - 1:position + le - 1]

