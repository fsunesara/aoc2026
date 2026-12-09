import collections

with open('input.txt', 'r') as f:
    grid = [[*line.strip()] for line in f if line.strip()]

visited = set()
queue = collections.deque()
directions = [(0,1), (-1,0), (0, -1), (1,0)] # right, up, left, down
print_costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}
connects_to = {
    (0,1): {'-', '7', 'J'},  # shapes that can be connected to from the right of a given space
    (-1,0): {'|', 'F', '7'}, # shapes that can be connected to above a given space
    (0,-1): {'-', 'F', 'L'},
    (1,0): {'|', 'L', 'J'}
}

def get_print_cost(r,c):
    return print_costs.get(grid[r][c], 0) * (1 + r + 1000*c)

def get_valid_positions(r,c):
    connectable_neighbors = []
    for dr, dc in directions:
        if (r + dr >= 0 and
            r + dr <= len(grid) - 1 and
            c + dc >= 0 and
            c + dc <= len(grid[r]) - 1 and
            grid[r+dr][c+dc] in connects_to[(dr,dc)]):
                connectable_neighbors.append((dr,dc))
    if len(connectable_neighbors) == 2:
        return list(set.intersection(*(connects_to[(-dr, -dc)] for dr, dc in connectable_neighbors)))

    connectable_neighbors.clear()
    for dr, dc in directions:
        if (r + dr >= 0 and
            r + dr <= len(grid) - 1 and
            c + dc >= 0 and
            c + dc <= len(grid[r]) - 1 and
            (grid[r+dr][c+dc] in connects_to[(dr,dc)] or
            grid[r+dr][c+dc] == '.')):
                connectable_neighbors.append((dr,dc))
    return list(set.intersection(*(connects_to[(-dr, -dc)] for dr, dc in connectable_neighbors)) if connectable_neighbors else set())

changed = True
while changed:  # repeat until a full pass fills nothing new
    changed = False
    visited.clear()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != '.':
                visited.add((i, j))
                queue.append((i, j))

    while queue:
        r, c = queue.popleft()
        if grid[r][c] == '.':
            vo = get_valid_positions(r, c)
            if len(vo) == 1:
                grid[r][c] = vo[0]
                changed = True
        for dr, dc in directions:
            if (r + dr >= 0 and
            r + dr <= len(grid) - 1 and
            c + dc >= 0 and
            c + dc <= len(grid[r]) - 1 and
            (r+dr,c+dc) not in visited):
                queue.append((r+dr, c+dc))
                visited.add((r+dr, c+dc))

# for g in grid:
#     print(g)
total_print_cost = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        total_print_cost += get_print_cost(i,j)
print(total_print_cost)
