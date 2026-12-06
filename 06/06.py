import collections

adjacent = collections.defaultdict(set)
with open('input.txt', 'r') as f:
    for line in f:
        if line.strip():
            n, adj = [l.strip() for l in line.split('-')]
            adjacent[n].update(adj.split(','))
            for a in adj.split(','):
                adjacent[a].add(n)

corners = {c for c in adjacent if len(adjacent[c]) == 2}
edges = {c for c in adjacent if len(adjacent[c]) == 3}
distance_from = {(c, c): 0 for c in corners}
queue = collections.deque()
queue.extend((c, d, 0) for c, d in distance_from)
while queue:
    corner, current, dist = queue.popleft()
    for adj in adjacent[current]:
        if (corner, adj) not in distance_from:
            distance_from[(corner, adj)] = dist + 1
            queue.append((corner, adj, dist + 1))

for (corner, id) in distance_from:
    if all(distance_from[(corner, id)] == distance_from[c, id] for c in corners):
        print('midpoint found', id)
        break
