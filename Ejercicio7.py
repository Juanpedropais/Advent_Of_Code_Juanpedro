from fractions import Fraction
import re
def read_input(filename):
    instructions = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            m = re.fullmatch(
                r"([A-Z]+) is at (-?\d+),(-?\d+)", line
            )
            if m:
                name, x, y = m.groups()
                instructions.append(("at", name, int(x), int(y)))
                continue
            m = re.fullmatch(
                r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",
                line
            )
            if m:
                name, dx, dy, origin = m.groups()
                instructions.append(
                    ("from", name, origin, int(dx), int(dy))
                )
                continue
            m = re.fullmatch(
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
                line
            )
            if m:
                name, a, b = m.groups()
                instructions.append(("between", name, a, b))
                continue
            raise ValueError(f"Invalid instruction: {line}")
    return instructions
def solve(instructions, target):
    names = set()
    for item in instructions:
        names.add(item[1])
        if item[0] == "from":
            names.add(item[2])
        elif item[0] == "between":
            names.add(item[2])
            names.add(item[3])
    names = sorted(names)
    if target not in names:
        raise ValueError(f"Este archivo:{target} no se ha encontrado")
    index = {name: i for i, name in enumerate(names)}
    n = len(names)
    rows = []
    for item in instructions:
        coefficients = [Fraction(0) for _ in range(n)]
        if item[0] == "at":
            _, name, x, y = item
            coefficients[index[name]] = Fraction(1)
            rhs = (Fraction(x), Fraction(y))
        elif item[0] == "from":
            _, name, origin, dx, dy = item
            coefficients[index[name]] += 1
            coefficients[index[origin]] -= 1
            rhs = (Fraction(dx), Fraction(dy))
        else:
            _, name, a, b = item
            coefficients[index[name]] += 2
            coefficients[index[a]] -= 1
            coefficients[index[b]] -= 1
            rhs = (Fraction(0), Fraction(0))
        rows.append([coefficients, rhs])
    pivot_rows = {}
    row_index = 0
    for col in range(n):
        pivot = None
        for r in range(row_index, len(rows)):
            if rows[r][0][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        rows[row_index], rows[pivot] = (
            rows[pivot], rows[row_index]
        )
        coefficients, rhs = rows[row_index]
        factor = coefficients[col]
        coefficients = [v / factor for v in coefficients]
        rhs = (rhs[0] / factor, rhs[1] / factor)
        rows[row_index] = [coefficients, rhs]
        for r in range(len(rows)):
            if r == row_index:
                continue
            other, other_rhs = rows[r]
            factor = other[col]
            if factor == 0:
                continue
            other = [
                other[i] - factor * coefficients[i]
                for i in range(n)
            ]
            other_rhs = (
                other_rhs[0] - factor * rhs[0],
                other_rhs[1] - factor * rhs[1]
            )
            rows[r] = [other, other_rhs]
        pivot_rows[col] = row_index
        row_index += 1
    for coefficients, rhs in rows:
        if all(v == 0 for v in coefficients):
            if rhs != (0, 0):
                raise ValueError("Ecuaciones Inconsistentes")
    target_col = index[target]
    if target_col not in pivot_rows:
        raise ValueError("El objetivo no ha sido determinado")
    coefficients, rhs = rows[pivot_rows[target_col]]
    for col, value in enumerate(coefficients):
        if col != target_col and value != 0:
            if col not in pivot_rows:
                raise ValueError("El objetivo no ha sido determinado")
    return rhs
def format_result(result):
    x, y = result
    def fmt(value):
        if value.denominator == 1:
            return str(value.numerator)
        return str(value)
    return f"{fmt(x)},{fmt(y)}"
def main():
    instructions = read_input("input.txt")
    shovel = solve(instructions, "SHOVEL")
    print("Part 1:", format_result(shovel))
    x_location = solve(instructions, "X")
    print("Part 2:", format_result(x_location))
if __name__ == "__main__":
    main()
