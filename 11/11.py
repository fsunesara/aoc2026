with open('input.txt', 'r') as f:
    instructions = [line.strip().split(' = ')[1] + ' else acc' if line.find('if') >= 0 else line.strip().split(' = ')[1] for line in f]

acc = 2026
for inst in instructions:
    acc = eval(inst)
print('part 1', acc)
