path = ['r', 'o', 'y', 'g', 'b', 'v']
index = {c: i + 1 for i, c in enumerate(path)}
rotation_factor = { c: i for i, c in enumerate(reversed(path))}

def rearrange_program(program: str) -> str:
    return "".join(sorted(program, key=lambda c: get_distance('r', c), reverse=True))

def get_distance(src: str, dst: str) -> int:
    if src == dst:
        return 6
    return (index[dst] + rotation_factor[src]) % 6

def get_total_distance(program: str) -> int:
    loc = 'r'
    distance = 0
    for c in program:
        distance += get_distance(loc, c)
        loc = c
    return distance

with open('input.txt', 'r') as f:
    program = f.readline()

print('without rearranging', get_total_distance(program))
program = rearrange_program(program)
print('with rearranging', get_total_distance(program))