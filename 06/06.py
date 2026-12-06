import collections
import itertools

adjacent = collections.defaultdict(list)
with open('input.txt', 'r') as f:
    for line in f:
        if line.strip():
            n, adj = [l.strip() for l in line.split('-')]
            for a in adj.split(','):
                if a not in adjacent[n]:
                    adjacent[n].append(a)
                if n not in adjacent[a]:
                    adjacent[a].append(n)

# find distances of all points from a given point
def find_distances_from(src):
    queue = collections.deque()
    queue.append((src, 0))
    result = {(src,src): 0}
    while queue:
        id, distance = queue.popleft()
        for adj in adjacent[id]:
            if (src, adj) not in result:
                result[(src, adj)] = distance + 1
                queue.append((adj, distance + 1))
    return result

# find distance between two specific points
def find_distance_between(src, dest):
    queue = collections.deque()
    queue.append((src, 0))
    visited = {src}
    while queue:
        id, distance = queue.popleft()
        if id == dest:
            return distance
        for adj in adjacent[id]:
            if adj not in visited:
                visited.add(adj)
                queue.append((adj, distance + 1))
    return -1

# get the actual path between 2 nodes
def trace_path(src, dest):
    queue = collections.deque()
    queue.append(src)
    visited = {src}
    parent = { src: None }
    while queue:
        id = queue.popleft()
        if id == dest:
            path = []
            ptr = dest
            while ptr is not None:
                path.append(ptr)
                ptr = parent[ptr]
            return path[::-1]
        for adj in adjacent[id]:
            if adj not in visited:
                visited.add(adj)
                parent[adj] = id
                queue.append(adj)
    return []

corners = {c for c in adjacent if len(adjacent[c]) == 2}
edges = {c for c in adjacent if len(adjacent[c]) == 3}

all_distances = {}
for c in corners:
    all_distances.update(find_distances_from(c))

def find_midpoint():
    for d in all_distances:
        corner = d[0]
        id = d[1]
        if all(all_distances[(corner, id)] == all_distances[c, id] for c in corners):
            return id

def build_relative_coord_grid(corner1, corner2):
    coords = {
        corner1: (0,0),
        corner2: (40,0)
    }
    queue = collections.deque([corner1, corner2])
    while queue:
        node = queue.popleft()
        for adj in adjacent[node]:
            if adj not in coords:
                col = (all_distances[corner1, adj] + all_distances[corner2, adj] - 40) // 2
                row = all_distances[corner1, adj] - col
                coords[adj] = (row, col)
                queue.append(adj)
    return coords

real_coordinates = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35)
}

real_deltas = {(c1, c2): (real_coordinates[c1][0] - real_coordinates[c2][0], real_coordinates[c1][1]- real_coordinates[c2][1]) for c1, c2 in itertools.combinations(real_coordinates, 2)}
valid_corner_pairs = [(c1, c2) for c1, c2 in itertools.permutations(corners, 2) if all_distances[c1, c2] == 40]

def find_correct_grid():
    for c1,c2 in valid_corner_pairs:
        grid = build_relative_coord_grid(c1, c2)
        deltas = {(s1, s2): (grid[s1][0] - grid[s2][0], grid[s1][1] - grid[s2][1]) for s1, s2 in itertools.combinations(real_coordinates, 2)}
        if all(deltas[(s1,s2)] == real_deltas[(s1,s2)] for s1,s2 in itertools.combinations(real_coordinates, 2)):
            return grid
    return {}


midpoint = find_midpoint()
print('midpoint:', midpoint)
grid = find_correct_grid()
offset_r = real_coordinates['1'][0] - grid['1'][0]
offset_c = real_coordinates['1'][1] - grid['1'][1]
print('coordinate of light 2026:', offset_r + grid['2026'][0], offset_c + grid['2026'][1])
