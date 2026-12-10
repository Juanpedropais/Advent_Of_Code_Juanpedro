import re
def to_octal(n):
    return int(oct(n)[2:])
def apply_button(n, button):
    if button.isdigit():
        a = int(button)
        return a if n == 0 else int(str(n) + button)
    if button.startswith('*'):
        return n * int(button[1:])
    if button.startswith('/'):
        return n // int(button[1:])
    if '->' in button:
        a, b = button.split('->')
        return int(str(n).replace(a, b))
    if button == 'oct':
        return to_octal(n)
    if button == 'bksp':
        return n // 10
    return n
def solve(buttons):
    reachable = {0}
    current = {0}
    for _ in range(3):
        next_values = set()
        for n in current:
            for button in buttons:
                next_values.add(apply_button(n, button))
        reachable.update(next_values)
        current = next_values
    return sum(reachable)
with open("input.txt") as f:
    data = f.read()
buttons = re.findall(r'\[([^\]]+)\]', data)
print(solve(buttons))
