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

operations = set()
with open('input.txt', 'r') as f:
    for button in f.readline().strip().split(' '):
        button = button.strip('[]')
        if button.startswith('*'):
            operations.add(multiply_function(int(button[1:])))
        elif button.startswith('/'):
            operations.add(divide_function(int(button[1:])))
        elif button == 'bksp':
            operations.add(backspace_function())
        elif button == 'oct':
            operations.add(octal_function())
        elif button.find('->') > 0:
            operations.add(replace_function(button[0], button[3:]))
        else:
            operations.add(append_function(button))

def part1():
    queue = collections.deque()
    visited = set()

    queue.append((0,0))
    visited.add(0)
    while queue:
        num, length = queue.popleft()
        if length == 3:
            continue
        for op in operations:
            res = op(num)
            if res not in visited:
                visited.add(res)
                queue.append((res, length + 1))
    print(sum(visited))

def part2():
    queue = collections.deque()
    visited = set()
    queue.append(0)
    visited.add(0)

    while queue:
        num = queue.popleft()
        for op in operations:
            res = op(num)
            if res not in visited:
                visited.add(res)
                queue.append(res)
    print(sum(visited))

part1()
part2()
