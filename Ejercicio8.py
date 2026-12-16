import math
def read_input(filename):
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())
    return seed, start, length
def part1(seed, start, length):
    password = seed
    step = 1
    while len(password) < start - 1 + length:
        section = password[step - 1:step - 1 + step]
        password += section[::-1]
        step += 1
    return password[start - 1:start - 1 + length]
def find_character(seed, position):
    seed_length = len(seed)
    while position >= seed_length:
        offset = position - seed_length
        step = (math.isqrt(8 * offset + 1) - 1) // 2
        position = (
            step
            + (step + 1) * (step + 2) // 2
            - 1
            - offset
        )
    return seed[position]
def part2(seed, start, length):
    new_start = start - 1 + 100000000000000
    return "".join(
        find_character(seed, new_start + i)
        for i in range(length)
    )
def main():
    seed, start, length = read_input("input.txt")
    print("Parte 1:", part1(seed, start, length))
    print("Parte 2:", part2(seed, start, length))
if __name__ == "__main__":
    main()
