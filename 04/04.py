def validate_permutation(perm_length, barcode):
    validator = [ '?' ] * perm_length
    for i in range(len(barcode)):
        if validator[i % perm_length] == '?':
            validator[i % perm_length] = barcode[i]
        elif barcode[i] != '?' and validator[i % perm_length] != barcode[i]:
            return False
    return True

def get_shortest_permutation(barcode):
    chars = {c for c in barcode if c != "?"}
    if len(chars) == 0: return 1

    for i in range(1, len(barcode) + 1):
        if validate_permutation(i, barcode):
            return i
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
part_2()
