def comp(s: str, l: int) -> bool:
    pat = list(s[0:l])
    for i in range(len(s)):
        if pat[i % l] == '?':
            pat[i % l] = s[i]
        if s[i] != '?' and s[i] != pat[i % l]:
            return False
    return True


def solve(input: str) -> int:
    lines = input.split('\n')
    result = 0
    for line in lines:
        for i in range(len(line)):
            if comp(line, i + 1):
                result += i + 1
                break
    return result

