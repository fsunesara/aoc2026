import math

with open('input.txt', 'r') as f:
    seed = f.readline().strip().split(' ')[1]
    pass_start = int(f.readline().strip().split(' ')[2])
    pass_len = int(f.readline().strip().split(' ')[2])

copied_from = { i: i for i in range(len(seed))}

def get_current_triangle(n):
    return (math.isqrt(8 * n - 1) + 1) // 2

def get_triangle_num(n):
    return (n * (n + 1)) // 2

def get_copied_from(idx) -> int:
    if idx in copied_from:
        return copied_from[idx]
    i = idx - len(seed) + 1
    cur_tri = get_current_triangle(i)
    nearest_tri_num = get_triangle_num(cur_tri)
    dist = nearest_tri_num - i
    target = cur_tri - 1 + dist

    true_index = get_copied_from(target)
    copied_from[idx] = true_index
    return true_index

def get_password(offset=0):
    password = ''
    for i in range(pass_start + offset - 1, pass_start + offset + pass_len - 1):
        idx = get_copied_from(i)
        password += seed[idx]
    return password

print('part 1', get_password())
print('part 2', get_password(100_000_000_000_000))
