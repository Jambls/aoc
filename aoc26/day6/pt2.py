puzzle = {}
with open("input.txt") as f:
    for line in f:
        source = line.split('-')[0]
        dests = line.strip().split('-')[1].split(',')
        puzzle[source] = dests

def populate(puzzle):
    fullpuzzle = puzzle.copy()
    for source in puzzle:
        for dest in puzzle[source]:
            if dest not in puzzle:
                fullpuzzle[dest] = [source]
            else:
                if source not in puzzle[dest]:
                    fullpuzzle[dest].append(source)
    return fullpuzzle

fullpuzzle = populate(puzzle)

while (fullpuzzle != puzzle):
    puzzle = fullpuzzle.copy()
    fullpuzzle = populate(puzzle)

#find corner
# puzzle = fullpuzzle.copy()
# print(fullpuzzle)

corners = []
edges= []
for light in puzzle:
    if len(puzzle[light]) == 2:
        corners.append(light)
    if len(puzzle[light]) == 3:
        edges.append(light)

perimiter = corners + edges 
ordered_perimiter = [corners[0]]
index = 1
perimiter.pop(perimiter.index(corners[0]))
while(len(perimiter) > 0):
    for light in perimiter:
        if ordered_perimiter[index -1] in fullpuzzle[light]:
            ordered_perimiter.append(light)
            perimiter.pop(perimiter.index(light))
            index +=1
            break


corners.sort(key=lambda x: ordered_perimiter.index(x))
x_size = ordered_perimiter.index(corners[1]) + 1
y_size = ordered_perimiter.index(corners[2]) - ordered_perimiter.index(corners[1]) + 1


grid = [['' for j in range(x_size)] for i in range(y_size)]

for i in range(len(grid[0])):
    grid[0][i] = ordered_perimiter[i]
    puzzle.pop(ordered_perimiter[i])
for i in range(1, len(grid)):
    grid[i][0] = ordered_perimiter[-i]
    puzzle.pop(ordered_perimiter[-i])


for i in range(1, len(grid)):
    for j in range(1, len(grid[0])):
        for point in puzzle:
            if {grid[i][j-1], grid[i-1][j]}.issubset(puzzle[point]):
                grid[i][j] = point
                puzzle.pop(point)
                break

for i in range(len(grid)):
    grid[i] = grid[i][::-1]

def findpoint(point):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == point:
                return (j+20, i+26)
            
point1 = findpoint('1')
point2 = findpoint('2')
point3 = findpoint('3')

three = [point1, point2, point3]
print(three)
print(findpoint('2026'))


