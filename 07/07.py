with open('input.txt', 'r') as f:
    instructions = {line.split(' ')[0]: line.strip() for line in f if line.strip()}

coords = {}

def process_location(location):
    print(f'now processing {location}')
    if location in coords:
        return True
    instruction = instructions.get(location, None)
    if not instruction:
        return False
    words = instruction.split(' ')
    location = words[0]

    if words[2] == 'at':
        x, y = words[-1].split(',')
        coords[location] = (int(x), int(y))
    elif words[2] == 'between':
        loc1 = words[3]
        loc2 = words[5]
        if process_location(loc1) and process_location(loc2):
            coords[location] = ((coords[loc1][0] + coords[loc2][0]) // 2, (coords[loc1][1] + coords[loc2][1]) // 2)
    else:
        x, y = words[2].split(',')
        relative_to = words[4]
        if process_location(relative_to):
            coords[location] = (coords[relative_to][0] + int(x), coords[relative_to][1] + int(y))

    return location in coords

for i in instructions:
    process_location(i)

print(coords['SHOVEL'])
