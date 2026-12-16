from collections import deque
TRACE_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
TRACES = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)}
}
TRACE_BY_OFFSETS = {
    frozenset(v): k for k, v in TRACES.items()
}
DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]
class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.size = {x: 1 for x in items}
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
    def number_of_sets(self):
        return sum(
            1 for x in self.parent
            if self.parent[x] == x
        )
def read_input(filename):
    with open(filename) as f:
        grid = [
            list(line.strip())
            for line in f
            if line.strip()
        ]
    if not grid:
        raise ValueError("Input Vacio")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("El texto debe ser rectangular")
    return {
        (r, c): grid[r][c]
        for r in range(len(grid))
        for c in range(width)
    }
class TraceSolver:
    def __init__(self, grid):
        self.grid = grid.copy()
        self.connected = {}
        self.undecided = {}
        self.pending = deque()
        for point, tile in self.grid.items():
            if tile == "#":
                continue
            self.connected[point] = set()
            r, c = point
            self.undecided[point] = {
                (r + dr, c + dc)
                for dr, dc in DIRECTIONS
                if self.grid.get((r + dr, c + dc), "#") != "#"
            }
            self.pending.append(point)
        self.segments = UnionFind(self.connected)
        for point, tile in self.grid.items():
            if tile not in TRACES:
                continue
            r, c = point
            expected = {
                (r + dr, c + dc)
                for dr, dc in TRACES[tile]
            }
            self.decide_edges_of(
                point,
                lambda other: other in expected
            )
    def decide_edge(self, a, b, connect):
        if b not in self.undecided[a]:
            return
        self.undecided[a].remove(b)
        self.undecided[b].remove(a)
        if connect:
            if len(self.connected[a]) >= 2:
                raise ValueError("Too many connections")
            if len(self.connected[b]) >= 2:
                raise ValueError("Too many connections")
            self.connected[a].add(b)
            self.connected[b].add(a)
            self.segments.union(a, b)
        self.pending.append(a)
        self.pending.append(b)
        for point in (a, b):
            edges = self.connected[point]
            if len(edges) == 2:
                offsets = {
                    (
                        other[0] - point[0],
                        other[1] - point[1]
                    )
                    for other in edges
                }
                self.grid[point] = TRACE_BY_OFFSETS[
                    frozenset(offsets)
                ]
    def decide_edges_of(self, point, connect_to):
        for other in list(self.undecided[point]):
            self.decide_edge(
                point,
                other,
                connect_to(other)
            )
    def repair(self):
        while self.pending:
            point = self.pending.popleft()
            if point not in self.connected:
                continue
            connected = len(self.connected[point])
            undecided = len(self.undecided[point])
            if connected + undecided < 2:
                raise ValueError(
                    f"Invalid connections at {point}"
                )
            if connected == 2:
                self.decide_edges_of(
                    point,
                    lambda _: False
                )
            elif connected + undecided == 2:
                self.decide_edges_of(
                    point,
                    lambda _: True
                )
    def prevent_premature_loops(self):
        if self.segments.number_of_sets() == 1:
            return False
        changed = False
        for point in list(self.connected):
            for other in list(self.undecided[point]):
                if (
                    self.segments.find(point)
                    == self.segments.find(other)
                ):
                    self.decide_edge(
                        point,
                        other,
                        False
                    )
                    changed = True
        return changed
    def printing_time(self):
        total = 0
        for (r, c), tile in self.grid.items():
            base_time = TRACE_TIMES.get(tile, 0)
            position_factor = 1 + r + 1000 * c
            total += base_time * position_factor
        return total
def part1(grid):
    solver = TraceSolver(grid)
    solver.repair()
    return solver.printing_time()
def part2(grid):
    solver = TraceSolver(grid)
    solver.repair()
    while solver.prevent_premature_loops():
        solver.repair()
    for point, connections in solver.connected.items():
        if len(connections) != 2:
            raise ValueError(
                f"Camino no resuleto en {point}: "
                f"{len(connections)} connecciones"
            )
    return solver.printing_time()
def main():
    grid = read_input("input.txt")
    print("Calculando Parte 1...")
    result1 = part1(grid)
    print("Parte 1:", result1, "microsegundos")
    print("\nCalculando Parte 2...")
    result2 = part2(grid)
    print("Parte 2:", result2, "microsegundos")
if __name__ == "__main__":
    main()
