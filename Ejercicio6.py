from collections import defaultdict
def read_graph(filename):
    graph = defaultdict(set)
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            node, neighbors = line.split("-")
            node = int(node)
            for neighbor in neighbors.split(","):
                neighbor = int(neighbor)
                graph[node].add(neighbor)
                graph[neighbor].add(node)
    return graph
def walk_border(graph, start, first):
    border = [start]
    previous = start
    current = first
    while True:
        border.append(current)
        if len(graph[current]) == 2:
            break
        candidates = [
            n for n in graph[current]
            if n != previous and len(graph[n]) <= 3
        ]
        if len(candidates) != 1:
            raise ValueError("No se puede reconstruir el borde")
        previous, current = current, candidates[0]
    return border
def build_grid(graph):
    corners = [
        node for node in graph
        if len(graph[node]) == 2
    ]
    start = corners[0]
    borders = [
        walk_border(graph, start, neighbor)
        for neighbor in graph[start]
    ]
    horizontal, vertical = borders
    if len(horizontal) != len(vertical):
        raise ValueError("La cuadrícula no es cuadrada")
    size = len(horizontal)
    grid = {}
    for x, node in enumerate(horizontal):
        grid[(x, 0)] = node
    for y, node in enumerate(vertical):
        grid[(0, y)] = node
    for y in range(1, size):
        for x in range(1, size):
            left = grid[(x - 1, y)]
            up = grid[(x, y - 1)]
            diagonal = grid[(x - 1, y - 1)]
            candidates = graph[left] & graph[up]
            candidates.discard(diagonal)
            if len(candidates) != 1:
                raise ValueError("Error reconstruyendo la cuadrícula")
            grid[(x, y)] = candidates.pop()
    return grid, size
def find_target(grid, anchors, target):
    positions = {
        node: position
        for position, node in grid.items()
        if node in set(anchors) | {target}
    }
    if len(positions) != len(anchors) + 1:
        raise ValueError("Falta alguna luz necesaria")
    for sign_x in (1, -1):
        for sign_y in (1, -1):
            for swap in (False, True):
                transformed = {}
                for node, (x, y) in positions.items():
                    if swap:
                        x, y = y, x
                    transformed[node] = (
                        sign_x * x,
                        sign_y * y
                    )
              offsets = set()
                for node, expected in anchors.items():
                    x, y = transformed[node]
                    offsets.add((
                        expected[0] - x,
                        expected[1] - y
                    ))
                if len(offsets) == 1:
                    offset_x, offset_y = offsets.pop()
                    x, y = transformed[target]
                    return (
                        x + offset_x,
                        y + offset_y
                    )
    raise ValueError("No se encontró una orientación válida")
def main():
    graph = read_graph("input.txt")
    grid, size = build_grid(graph)
    middle = size // 2
    part1 = grid[(middle, middle)]
    print("Parte 1:", part1)
    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    target = 2026
    part2 = find_target(grid, anchors, target)
    print("Parte 2:", part2)
if __name__ == "__main__":
    main()
