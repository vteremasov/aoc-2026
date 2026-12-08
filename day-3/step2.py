# #..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#

def get_square_from_diagonal(
    p1: tuple[int, int],
    p2: tuple[int, int],
    height: int,
    width: int,
) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]] | None:
    r1, c1 = p1
    r2, c2 = p2

    dr = r2 - r1
    dc = c2 - c1

    if (dr == 0 and dc == 0) or (dr % 2) != (dc % 2):
        return None

    r3, c3 = (r1 + r2 - dc) // 2, (c1 + c2 + dr) // 2
    r4, c4 = (r1 + r2 + dc) // 2, (c1 + c2 - dr) // 2

    if not (0 <= r3 < height and 0 <= c3 < width and 0 <= r4 < height and 0 <= c4 < width):
        return None

    return (p1, (r3, c3), p2, (r4, c4))

def solve(input: str) -> int:
    map = input.split("\n")
    points = []

    for y in range(len(map)):
        for x in range(len(map[0])):
            if map[x][y] == '#':
                points.append((x, y))

    result = 0
    visited = set()

    for i in range(len(points) - 1):
        for j in range(1, len(points)):
            (x , y ) = points[i]
            (x1, y1) = points[j]
            if x <= x1 and y <= y1:
                coords = get_square_from_diagonal((x, y), (x1, y1), len(map), len(map[0]))
                if coords is not None:
                    (_, (x2, y2), _, (x3, y3)) = coords
                    hash = f"{sorted([(x, y), (x1, y1), (x2, y2), (x3, y3)], key=lambda el: (el[0], el[1]))}"
                    if map[x2][y2] == '#' and map[x3][y3] == '#' and hash not in visited:
                        visited.add(hash)
                        result += 1

    return result
