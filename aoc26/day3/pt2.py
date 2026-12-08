grid = []
with open("input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))
count = 0

def lazy(a, b):
    if a >= len(grid) or a < 0 or b >= len(grid[0]) or b < 0:
        return '.'
    else:
        return grid[a][b]

for i in range(len(grid)-1):
    for j in range(len(grid[i])-1):
        if grid[i][j] == '#':
            for k in range(1,min((len(grid)-i), len(grid[i])-j)):
                for l in range(len(grid[i])):
                    if lazy(i+k, j+l) == '#' :
                        if lazy(i-l, j+k) == '#':
                            if lazy(i+k-l, j+k+l) == '#':
                                count += 1
                    # print(i, j, k, l)

print(count)

