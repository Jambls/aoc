import copy
import sys
# print(sys.getrecursionlimit())
sys.setrecursionlimit(100000)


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

def follow(i,j, entry_dir):
    c = pget(i,j)
    if c in '.#':
        return(i,j)
    if entry_dir == 'u':
        if c == 'F':
            return follow(i, j+1, 'r')
        elif c == '7':
            return follow(i, j-1, 'l')
        elif c == '|':
            return follow(i-1, j, 'u')
        else:
            return (i,j)
    if entry_dir == 'd':
        if c == 'L':
            return follow(i, j+1, 'r')
        elif c == 'J':
            return follow(i, j-1, 'l')
        elif c == '|':
            return follow(i+1, j, 'd')
        else:
            return (i, j)
    if entry_dir == 'r':
        if c == 'J':
            return follow(i-1, j, 'u')
        elif c == '7':
            return follow(i+1, j, 'd')
        elif c == '-':
            return follow(i, j+1, 'r')
        else:
            return (i,j)
    if entry_dir == 'l':
        if c == 'F':
            return follow(i+1, j, 'd')
        elif c == 'L':
            return follow(i-1, j, 'u')
        elif c == '-':
            return follow(i, j-1, 'l')
        else:
            return (i,j)
        
def follow_first(i,j, entry_dir):
    if entry_dir == 'u':
        if uppoint(i,j):
            return follow(i-1, j, 'u')
    if entry_dir == 'd':
        if downpoint(i,j):
            return follow(i+1, j, 'd')
    if entry_dir == 'r':
        if rightpoint(i,j):
            return follow(i, j+1, 'r')
    if entry_dir == 'l':
        if leftpoint(i,j):
            return follow(i, j-1, 'l')


def upblock(i, j):
    c = pget(i-1,j)
    if c == '-' or c == '#' or c == 'J' or c == 'L':
        return True
    for dir in ['d', 'l', 'r']:
        if follow_first(i,j,dir) == (i-1,j):
            return True
    return False

def downblock(i, j):
    c = pget(i+1,j)
    if c == '-' or c == '#' or c == '7' or c == 'F':
        return True
    for dir in ['u', 'l', 'r']:
        if follow_first(i,j,dir) == (i+1,j):
            return True
    return False

def leftblock(i, j):
    c = pget(i,j-1)
    if c == '|' or c == '#' or c == '7' or c == 'J':
        return True
    for dir in ['u', 'd', 'r']:
        if follow_first(i,j,dir) == (i,j-1):
            return True
    return False

def rightblock(i, j):
    c = pget(i,j+1)
    if c == '|' or c == '#' or c == 'F' or c == 'L':
        return True
    for dir in ['u', 'd', 'l']:
        if follow_first(i,j,dir) == (i,j+1):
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