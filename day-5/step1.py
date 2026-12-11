from enum import Enum
from itertools import combinations


class Operator(Enum):
    DIVE = "/"
    MULT = "*"
    REPL = "->"
    OCT = "oct"
    BKSP = "bksp"


def parse(ops: list[str]) -> list[tuple[Operator, int, int]]:
    result = []
    for op in ops:
        if Operator.DIVE.value in op:
            result.append((Operator.DIVE, int(op[2]), 0))
        elif Operator.MULT.value in op:
            result.append((Operator.MULT, int(op[2]), 0))
        elif Operator.REPL.value in op:
            result.append((Operator.REPL, int(op[1]), int(op[4])))
        elif Operator.OCT.value in op:
            result.append((Operator.OCT, 0, 0))
        elif Operator.BKSP.value in op:
            result.append((Operator.BKSP, 0, 0))
        else:
            result.append((None, int(op[1]), 0))
    return result


def eval_ops(val: int, ops: list[tuple[Operator, int, int]]) -> int:
    for op, arg1, arg2 in ops:
        if op == Operator.DIVE:
            val //= arg1
        elif op == Operator.MULT:
            val *= arg1
        elif op == Operator.REPL:
            val = int(str(val).replace(str(arg1), str(arg2)))
        elif op == Operator.OCT:
            val = int(oct(val)[2:])
        elif op == Operator.BKSP:
            val = int(str(val)[:-1]) if len(str(val)) > 1 else 0
        else:
            val = arg1 if val == 0 else int(f"{val}{arg1}")
    return val


def solve(input: str) -> int:
    comb = 3
    operations = parse(input.split(" ") * comb)
    results = set()
    for c in range(1, comb + 1):
        for p in combinations(operations, c):
            res = eval_ops(0, list(p))
            results.add(res)

    return sum(results)
