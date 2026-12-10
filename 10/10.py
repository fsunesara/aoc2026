import collections

regions = []
directions = [(0, 1), (-1, 0), (0, -1), (1, 0)]
with open('input.txt', 'r') as f:
    lines = f.read().split('\n\n')

for line in lines:
    regions.append([[*l] for l in line.split('\n')])

regions[-1] = regions[-1][:-1]

def single_source_bfs(r, c, region):
    queue = collections.deque([(r, c, 0)])
    visited = {(r,c)}
    while queue:
        r, c, path_len = queue.popleft()
        if region[r][c] == 'S':
            return path_len
        for dr, dc in directions:
            if (
                r + dr >= 0 and
                r + dr < len(region) and
                c + dc >= 0 and
                c + dc < len(region[r]) and
                (r + dr, c + dc) not in visited and
                region[r + dr][c + dc] in {'.', 'S'}
            ):
                visited.add((r + dr, c + dc))
                queue.append((r + dr, c + dc, path_len + 1))
    return 0

total_prod = 1
for region in regions:
    path_len_sums = 0
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == '@':
                path_len_sums += single_source_bfs(i, j, region)
    total_prod *= path_len_sums

print('part 1', total_prod)
