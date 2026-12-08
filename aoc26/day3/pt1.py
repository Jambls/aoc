grid = []
with open("input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))
count = 0
for i in range(len(grid)-1):
    for j in range(len(grid[i])-1):
        if grid[i][j] == '#':
            for k in range(1,min((len(grid)-i), len(grid[i])-j)):
                if grid[i+k][j] == '#' :
                    if grid[i][j+k] == '#':
                        if grid[i+k][j+k] == '#':
                            count += 1
                            # print(i, j, k)

print(count)

