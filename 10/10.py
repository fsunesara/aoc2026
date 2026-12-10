import collections
import heapq

regions = []
directions = [(0, 1), (-1, 0), (0, -1), (1, 0)]
with open("input.txt", "r") as f:
    lines = f.read().split("\n\n")

for line in lines:
    regions.append([[*l] for l in line.split("\n")])

regions[-1] = regions[-1][:-1]


def get_distances_from(i, j, region):
    distances_from = {}
    queue = collections.deque([(i, j, 0)])
    visited = {(i, j)}
    while queue:
        r, c, dist = queue.popleft()
        distances_from[(r, c)] = dist
        for dr, dc in directions:
            if (
                r + dr >= 0
                and r + dr < len(region)
                and c + dc >= 0
                and c + dc < len(region[r])
                and (r + dr, c + dc) not in visited
                and region[r + dr][c + dc] in {".", "@"}
            ):
                visited.add((r + dr, c + dc))
                queue.append((r + dr, c + dc, dist + 1))
    return distances_from


def get_shortest_path(starts: list[tuple[int, int]], region, df):
    fp = max(df[(r, c)] for r, c in starts)
    heap = [(fp, 0, starts)]
    visited = {tuple(starts)}
    while heap:
        score, path_len, points = heapq.heappop(heap)
        if all(region[r][c] == "S" for r, c in points):
            return score
        for dr, dc in directions:
            next = []
            for r, c in points:
                if (
                    r + dr >= 0
                    and r + dr < len(region)
                    and c + dc >= 0
                    and c + dc < len(region[r])
                    and region[r + dr][c + dc] in {".", "S", "@"}
                ):
                    next.append((r + dr, c + dc))
                else:
                    next.append((r, c))
            if tuple(next) not in visited:
                furthest_point = max(df[(r, c)] for r, c in next)
                heapq.heappush(heap, (furthest_point + path_len + 1, path_len + 1, next))
                visited.add(tuple(next))
    return 0

distances_from = collections.defaultdict(dict)
for r, region in enumerate(regions):
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == "S":
                distances_from[r].update(get_distances_from(i, j, region))

total_prod = 1
for r, region in enumerate(regions):
    path_len_sums = 0
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == "@":
                path_len_sums += get_shortest_path([(i, j)], region, distances_from[r])
    total_prod *= path_len_sums

print("part 1", total_prod)

total_prod = 1
for r, region in enumerate(regions):
    starts = []
    path_len = 0
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == "@":
               starts.append((i,j))
    path_len = get_shortest_path(starts, region, distances_from[r])
    total_prod *= path_len
print("part 2", total_prod)
