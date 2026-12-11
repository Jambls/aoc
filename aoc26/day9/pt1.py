import copy

grid = []
with open("input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))

def pget(i, j):
    if i < 0 or i >= len(grid):
        return '#'
    if j < 0 or j >= len(grid[0]):
        return '#'
    return grid[i][j]

def upblock(i, j):
    c = pget(i-1,j)
    if c == '-' or c == '#' or c == 'J' or c == 'L':
        return True
    return False

def downblock(i, j):
    c = pget(i+1,j)
    if c == '-' or c == '#' or c == '7' or c == 'F':
        return True
    return False

def leftblock(i, j):
    c = pget(i,j-1)
    if c == '|' or c == '#' or c == '7' or c == 'J':
        return True
    return False

def rightblock(i, j):
    c = pget(i,j+1)
    if c == '|' or c == '#' or c == 'F' or c == 'L':
        return True
    return False

def uppoint(i, j):
    c = pget(i-1,j)
    if c == '|' or c == '7' or c == 'F':
        return True
    return False

def downpoint(i, j):
    c = pget(i+1,j)
    if c == '|' or c == 'J' or c == 'L':
        return True
    return False

def leftpoint(i, j):
    c = pget(i,j-1)
    if c == '-' or c == 'F' or c == 'L':
        return True
    return False

def rightpoint(i, j):
    c = pget(i,j+1)
    if c == '-' or c == '7' or c == 'J':
        return True
    return False

def process(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] != '.':
                continue
            elif upblock(i,j) and leftblock(i,j) or rightpoint(i,j) and downpoint(i,j) : #or (rightpoint(i,j) or downpoint(i,j)) and upblock(i,j) and leftblock(i,j):
                grid[i][j] = 'F'
            elif upblock(i,j) and rightblock(i,j) or leftpoint(i,j) and downpoint(i,j) : #or (leftpoint(i,j) or downpoint(i,j)) and upblock(i,j) and rightblock(i,j):
                grid[i][j] = '7'
            elif downblock(i,j) and leftblock(i,j) or rightpoint(i,j) and uppoint(i,j) : #or (rightpoint(i,j) or uppoint(i,j)) and downblock(i,j) and leftblock(i,j):
                grid[i][j] = 'L'
            elif downblock(i,j) and rightblock(i,j) or leftpoint(i,j) and uppoint(i,j) : #or (leftpoint(i,j) or uppoint(i,j)) and downblock(i,j) and rightblock(i,j):
                grid[i][j] = 'J'
            elif upblock(i,j) and downblock(i,j) or rightpoint(i,j) and leftpoint(i,j) : #or (rightpoint(i,j) or leftpoint(i,j)) and upblock(i,j) and downblock(i,j):
                grid[i][j] = '-'
            elif leftblock(i,j) and rightblock(i,j) or uppoint(i,j) and downpoint(i,j) : #or (uppoint(i,j) or downpoint(i,j)) and leftblock(i,j) and rightblock(i,j):
                grid[i][j] = '|'


oldgrid = copy.deepcopy(grid)
process(grid)
while grid != oldgrid:
    oldgrid = copy.deepcopy(grid)
    process(grid)

# for line in grid:
#     print(line)
times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13, '#':0, '.':0}

total = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        total += (1 + i + 1000 * j) * times[grid[i][j]]
    
print(total)