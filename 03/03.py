with open("input.txt", "r") as f:
    grid = [list(line.strip()) for line in f if line.strip()]

NUM_ROWS = len(grid)
NUM_COLS = len(grid[0])
trees = { (i, j) for i in range(NUM_ROWS) for j in range(NUM_COLS) if grid[i][j] == "#"}

def find_squares(row, col) -> int:
    square_size = 1
    num_squares = 0
    while square_size < NUM_ROWS and square_size < NUM_COLS:
        rotation = 0
        while rotation < square_size:
            if (
                (row + rotation, col + square_size - rotation) in trees # top right
                and (row + square_size, col + square_size - (2 * rotation)) in trees # bottom right
                and (row + square_size - rotation, col - rotation) in trees # bottom left
            ):
                num_squares += 1
            rotation += 1
        square_size += 1
    return num_squares

total_num_squares = 0
for i, j in trees:
    total_num_squares += find_squares(i, j)

print('total number of squares', total_num_squares)
