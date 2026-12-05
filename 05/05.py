import itertools
import collections

def multiply_function(multiplier: int):
    return lambda num: (num * multiplier) if (num * multiplier) < 10000 else num

def divide_function(divisor: int):
    return lambda dividend: dividend // divisor

def backspace_function():
    return lambda num: num // 10

def octal_function():
    return lambda num: int(format(num, 'o')) if int(format(num, 'o')) < 10000 else num

def replace_function(old, new):
    return lambda num: int(str(num).replace(old, new)) if int(str(num).replace(old, new)) < 10000 else num

def append_function(digit):
    return lambda num: int(str(num) + digit) if int(str(num) + digit) < 10000 else num

button_map = {}
with open('input.txt', 'r') as f:
    for button in f.readline().strip().split(' '):
        button = button.strip('[]')
        if button.startswith('*'):
            button_map[button] = multiply_function(int(button[1:]))
        elif button.startswith('/'):
            button_map[button] = divide_function(int(button[1:]))
        elif button == 'bksp':
            button_map[button] = backspace_function()
        elif button == 'oct':
            button_map[button] = octal_function()
        elif button.find('->') > 0:
            button_map[button] = replace_function(button[0], button[3:])
        else:
            button_map[button] = append_function(button)

def part1():
    results = set()
    for sequence in itertools.product(button_map.keys(), repeat=3):
        res = 0
        for button in sequence:
            res = button_map[button](res)
        results.add(res)
    print(sum(results))

def part2():
    queue = collections.deque()
    visited = set()

    for function in button_map.values():
        visited.add(function(0))

    for v in visited:
        queue.append(v)

    while queue:
        num = queue.popleft()
        for function in button_map.values():
            res = function(num)
            if res not in visited:
                visited.add(res)
                queue.append(res)
    print(sum(visited))

part1()
part2()
