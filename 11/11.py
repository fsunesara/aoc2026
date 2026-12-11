with open('input.txt', 'r') as f:
    instructions = [line.strip().split(' = ')[1] for line in f]

acc = 2026
for inst in instructions:
    acc = eval(inst + ' else acc' if inst.find('if') >= 0 else inst)
print('part 1', acc)
