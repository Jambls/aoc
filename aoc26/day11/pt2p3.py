puzzle = []
with open("input.txt") as f:
    for line in f:
        puzzle.append(line.strip())

def process(acc, puzzle, index):
    if "if" in line:
        cond = line.split(' ')[7]
        num = int(line.split(' ')[8])
        if cond == '<' and not acc < num or cond == '>' and not acc > num:
            return acc
    if '+' in line:
        num = int(line.split(' ')[4])
        return acc + num
    if '-' in line:
        num = int(line.split(' ')[2])
        return num - acc

def process(acc, puzzle, index):
    if index < 0:
        return acc
    line = puzzle[index]
    if '+' in line:
        num = int(line.split(' ')[4])
        newacc = acc - num
    if '-' == line.split(' ')[3]:
        num = int(line.split(' ')[2])
        newacc = num - acc
    if "if" in line:
        cond = line.split(' ')[7]
        num = int(line.split(' ')[8])
        if cond == '<' and not newacc < num or cond == '>' and not newacc > num :
            # newacc isn't valid
            newacc == None
        if cond == '<' and not acc < num or cond == '>' and not acc > num:
            branch = process(acc, puzzle, index -1)
            if branch is not None:
                return process(branch, puzzle, index -2)
            else:
                return branch
    
    return process(newacc, puzzle, index-1)



acc = 2026
result = 0
location = process(acc, puzzle, len(puzzle) -1)
# while result != 2026:
#     acc = location
#     for line in puzzle[::-1]:
#         acc = process(acc, line)
#     result = acc
#     location += 1
print(location)


print(acc)
print(len(acc))