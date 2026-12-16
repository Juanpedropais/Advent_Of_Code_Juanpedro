def solve(filename):
    shapes = {
        '|': {'U', 'D'},
        '-': {'L', 'R'},
        'F': {'D', 'R'},
        '7': {'D', 'L'},
        'L': {'U', 'R'},
        'J': {'U', 'L'}
    }
    costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    directions = {
        'U': (-1, 0),
        'D': (1, 0),
        'L': (0, -1),
        'R': (0, 1)
    }
    opposite = {
        'U': 'D',
        'D': 'U',
        'L': 'R',
        'R': 'L'
    }
    with open(filename) as f:
        grid = [
            line.strip()
            for line in f
            if line.strip()
        ]
    height = len(grid)
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("El texto tiene que ser rectangular")
    candidates = {}
    for r in range(height):
        for c in range(width):
            cell = grid[r][c]
            if cell == '#':
                continue
            if cell in shapes:
                candidates[(r, c)] = {cell}
            elif cell == '.':
                candidates[(r, c)] = set(shapes)
            else:
                raise ValueError(f"Celda desconocida:{cell}")
    changed = True
    while changed:
        changed = False
        for (r, c), options in list(candidates.items()):
            valid_options = set()
            for shape in options:
                valid = True
                for direction, (dr, dc) in directions.items():
                    nr = r + dr
                    nc = c + dc
                    connects = direction in shapes[shape]
                    if not (0 <= nr < height and 0 <= nc < width):
                        if connects:
                            valid = False
                            break
                    elif grid[nr][nc] == '#':
                        if connects:
                            valid = False
                            break
                    else:
                        neighbor_options = candidates[(nr, nc)]
                        compatible = any(
                            (opposite[direction] in shapes[neighbor])
                            == connects
                            for neighbor in neighbor_options
                        )
                        if not compatible:
                            valid = False
                            break
                if valid:
                    valid_options.add(shape)
            if valid_options != options:
                candidates[(r, c)] = valid_options
                changed = True
            if not valid_options:
                raise ValueError(
                    f"La ubicacion {(r, c)} no es valida"
                )
    total = 0
    result_grid = [
        list(row) for row in grid
    ]
    for (r, c), options in candidates.items():
        if len(options) == 1:
            shape = next(iter(options))
            result_grid[r][c] = shape
            position_factor = 1 + r + 1000 * c
            total += costs[shape] * position_factor
    print("Repaired board:")
    for row in result_grid:
        print("".join(row))
    return total
if __name__ == "__main__":
    result = solve("input.txt")
    print("\nParte 1:", result, "microseconds")
