def min_instructions(barcode):
    n = len(barcode)
    for k in range(1, n + 1):
        valid = True
        for i in range(n):
            a = barcode[i]
            b = barcode[i % k]
            if a != '?' and b != '?' and a != b:
                valid = False
                break
        if valid:
            return k
    return n
with open("input.txt") as f:
    barcodes = [line.strip() for line in f if line.strip()]
print(sum(min_instructions(b) for b in barcodes))
