import itertools

def validate_permutation(permutation, barcode):
    for i in range(len(barcode)):
        j = i % len(permutation)
        if barcode[i] != "?" and barcode[i] != permutation[j]:
            return False
    return True

def get_shortest_permutation(barcode):
    chars = {c for c in barcode if c != "?"}
    if len(chars) == 0: return 1

    for i in range(1, len(barcode) + 1):
        for p in itertools.product(chars, repeat=i):
            if validate_permutation(p, barcode):
                return len(p)
    return 0

def part_1():
    with open("input.txt", "r") as f:
        barcodes = [line.strip() for line in f if line.strip()]

    total_instructions = 0
    for barcode in barcodes:
        total_instructions += get_shortest_permutation(barcode)

    print('total instructions', total_instructions)

def part_2():
    with open("input.txt", "r") as f:
        barcode = "".join(f.read().splitlines())
    print('total instructions (single barcode)', get_shortest_permutation(barcode))

part_1()
# part_2()
