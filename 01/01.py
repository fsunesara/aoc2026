import collections
import heapq
import math

ids = collections.defaultdict(int)
with open('input.txt', 'r') as f:
    for line in f:
        ids[int(line.strip())] += 1

most_common = heapq.nlargest(3, ids, key=ids.get)
least_common = heapq.nsmallest(3, ids, key=ids.get)
print('most common', math.prod(most_common))
print('least common', math.prod(least_common))
