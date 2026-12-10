def solve(grid):
    trees = {
        (x, y)
        for y, row in enumerate(grid)
        for x, c in enumerate(row)
        if c == '#'
    }
    result = 0
    for x1, y1 in trees:
        for x2, y2 in trees:
            if x2 <= x1 or y2 < y1:
                continue
            dx = x2 - x1
            dy = y2 - y1
            p3 = (x1 - dy, y1 + dx)
            p4 = (x2 - dy, y2 + dx)
            if p3 in trees and p4 in trees:
                result += 1
    return result
with open("input.txt") as f:
    grid = [line.strip() for line in f if line.strip()]
print(solve(grid))
