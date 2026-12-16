from collections import deque, Counter
from heapq import heappush, heappop
from math import prod
DIRECTIONS = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
]
def read_input(filename):
    with open(filename) as f:
        content = f.read().strip()
    return [
        [line.strip() for line in block.splitlines() if line.strip()]
        for block in content.split("\n\n")
        if block.strip()
    ]
def prepare(grid):
    height = len(grid)
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("El texto no es rectangular")
    walkable = set()
    robots = []
    shelters = set()
    for r in range(height):
        for c in range(width):
            cell = grid[r][c]
            pos = (r, c)
            if cell != "#":
                walkable.add(pos)
            if cell == "@":
                robots.append(pos)
            elif cell == "S":
                shelters.add(pos)
    if len(robots) != len(shelters):
        raise ValueError("El numero de robots y huecos difiere")
    return walkable, tuple(sorted(robots)), shelters
def bfs(start, walkable):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRECTIONS:
            nxt = (r + dr, c + dc)
            if nxt in walkable and nxt not in distances:
                distances[nxt] = distances[(r, c)] + 1
                queue.append(nxt)
    return distances
def part1(grid):
    walkable, robots, shelters = prepare(grid)
    if not robots:
        return 0
    shelters = sorted(shelters)
    distances = []
    for robot in robots:
        d = bfs(robot, walkable)
        distances.append([
            d.get(shelter, float("inf"))
            for shelter in shelters
        ])
    dp = {0: 0}
    for robot_distances in distances:
        new_dp = {}
        for mask, cost in dp.items():
            for j, distance in enumerate(robot_distances):
                if mask & (1 << j):
                    continue
                if distance == float("inf"):
                    continue
                new_mask = mask | (1 << j)
                new_cost = cost + distance
                if new_cost < new_dp.get(new_mask, float("inf")):
                    new_dp[new_mask] = new_cost
        dp = new_dp
    full_mask = (1 << len(shelters)) - 1
    if full_mask not in dp:
        raise ValueError("No existe asignamiento valido")
    return dp[full_mask]
def part2(grid):
    walkable, robots, shelters = prepare(grid)
    if not robots:
        return 0
    shelters = frozenset(shelters)r
    nearest = {}
    queue = deque()
    for shelter in shelters:
        nearest[shelter] = 0
        queue.append(shelter)
    while queue:
        pos = queue.popleft()
        r, c = pos
        for dr, dc in DIRECTIONS:
            nxt = (r + dr, c + dc)
            if nxt in walkable and nxt not in nearest:
                nearest[nxt] = nearest[pos] + 1
                queue.append(nxt)
    def heuristic(state):
        return max(nearest.get(pos, float("inf")) for pos in state)
    start = tuple(sorted(robots))
    if heuristic(start) == float("inf"):
        raise ValueError("Un robot no puede alcanzar ninguna posicion")
    queue = []
    heappush(queue, (heuristic(start), 0, start))
    best = {start: 0}
    while queue:
        estimated, cost, state = heappop(queue)
        if cost != best.get(state):
            continue
        if all(pos in shelters for pos in state):
            return cost
        for dr, dc in DIRECTIONS:
            wanted = []
            for r, c in state:
                nxt = (r + dr, c + dc)
                if nxt in walkable:
                    wanted.append(nxt)
                else:
                    wanted.append((r, c))
            counts = Counter(wanted)
            next_state = tuple(sorted(
                state[i] if counts[wanted[i]] > 1 else wanted[i]
                for i in range(len(state))
            ))
            if next_state == state:
                continue
            new_cost = cost + 1
            if new_cost < best.get(next_state, float("inf")):
                h = heuristic(next_state)
                if h == float("inf"):
                    continue
                best[next_state] = new_cost
                heappush(
                    queue,
                    (new_cost + h, new_cost, next_state)
                )
    raise ValueError("No solution found")
def main():
    regions = read_input("input.txt")
    results1 = []
    results2 = []
    for i, grid in enumerate(regions, 1):
        print(f"Processing region {i}...")
        result1 = part1(grid)
        result2 = part2(grid)
        results1.append(result1)
        results2.append(result2)
        print("Parte 1:", result1)
        print("Parte 2:", result2)
    print("\n-------------------------")
    print("PARTE 1:", prod(results1))
    print("PARTE 2:", prod(results2))
    print("-------------------------")
if __name__ == "__main__":
    main()
