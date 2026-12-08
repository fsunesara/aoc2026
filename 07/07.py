import collections
import numpy

with open('input.txt', 'r') as f:
    # instructions = {line.split(' ')[0]: line.strip() for line in f if line.strip()}
    instructions = [line.strip() for line in f if line.strip()]

coords = {}

locs = set()
instruction_types = []
for instruction in instructions:
    words = instruction.split(' ')
    location = words[0]
    locs.add(location)
    if words[2] == 'at':
        x, y = words[-1].split(',')
        coords[location] = (int(x), int(y))
        instruction_types.append(('direct', location, int(x), int(y)))
    elif words[2] == 'between':
        end1 = words[3]
        end2 = words[5]
        locs.add(end1)
        locs.add(end2)
        instruction_types.append(('midpoint', location, end1, end2))
    else:
        x, y = words[2].split(',')
        relative_to = words[4]
        locs.add(relative_to)
        instruction_types.append(('relative', location, relative_to, int(x), int(y)))

locations = list(locs)
print(len(locations))
print(len(instruction_types))
loc_to_idx = {loc: idx for idx, loc in enumerate(locations)}
x_coords_sys = numpy.empty((0,len(locations)))
y_coords_sys = numpy.empty((0, len(locations)))
bx = numpy.array([])
by = numpy.array([])

print(x_coords_sys.shape)

for i, inst in enumerate(instruction_types):
    xrow = numpy.zeros(len(locations))
    yrow = numpy.zeros(len(locations))
    type = inst[0]
    match type:
        case 'midpoint':
            mid = loc_to_idx[inst[1]]
            end1 = loc_to_idx[inst[2]]
            end2 = loc_to_idx[inst[3]]
            xrow[mid] = 2
            xrow[end1] = -1
            xrow[end2] = -1
            yrow[mid] = 2
            yrow[end1] = -1
            yrow[end2] = -1
            bx = numpy.append(bx, 0)
            by = numpy.append(by, 0)

        case 'relative':
            loc = loc_to_idx[inst[1]]
            rel = loc_to_idx[inst[2]]
            x = inst[3]
            y = inst[4]
            xrow[loc] = 1
            xrow[rel] = -1
            bx = numpy.append(bx, x)
            yrow[loc] = 1
            yrow[rel] = -1
            by = numpy.append(by, y)
        case 'direct':
            loc = loc_to_idx[inst[1]]
            x = inst[2]
            y = inst[3]
            xrow[loc] = 1
            bx = numpy.append(bx, x)
            yrow[loc] = 1
            by = numpy.append(by, y)
    x_coords_sys = numpy.vstack([x_coords_sys, xrow])
    y_coords_sys = numpy.vstack([y_coords_sys, yrow])

print(x_coords_sys.shape, bx.shape)
x_res = numpy.linalg.lstsq(x_coords_sys, bx)
y_res = numpy.linalg.lstsq(y_coords_sys, by)
coord_list = numpy.column_stack((x_res[0], y_res[0]))

print(coord_list[loc_to_idx['SHOVEL']])
print(coord_list[loc_to_idx['X']])
