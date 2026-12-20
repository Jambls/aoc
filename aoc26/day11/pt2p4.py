puzzle = []
with open("input.txt") as f:
    for line in f:
        puzzle.append(line.strip())

def process_fw(acc, line):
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
    # print(acc, index, puzzle[index])
    if index < 0:
        return acc
    if acc == None:
        return None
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
            newacc = None
        if cond == '<' and not acc < num or cond == '>' and not acc > num:
            branch = process(acc, puzzle, index -1)
            if branch is not None:
                return branch
    
    return process(newacc, puzzle, index-1)



acc = 2026
results = []
location = process(acc, puzzle, len(puzzle) -1)
acc = location

def full_process_fw(acc):
    for line in puzzle:
        acc = process_fw(acc, line)
    return acc
print(location)
print(full_process_fw(location))

min = location
while (full_process_fw(min) == 2026):
    min -= 1000
min += 1000
print(min)

while (full_process_fw(min) == 2026):
    min -= 1
min += 1
print("mid_min", min)

max = location
while (full_process_fw(max) == 2026):
    max += 1000
max -= 1000

while (full_process_fw(max) == 2026):
    max += 1
max -= 1
print("mid_max", max)

# for i in range(min, min-10000, -1):
#     if full_process_fw(i) == 2026:
#         min = i

# print("min", min)

count = 0

for i in range(max, max + 1000000):
    if full_process_fw(i) == 2026:
        count += 1

print(count)
print(max - min)

# for i in range(location-1000, location + 1000):
#     acc = i
#     for line in puzzle:
#         acc = process_fw(acc, line)
#     if acc == 2026:
#         results.append(i)
# print(len(results))

# print(acc)
# print(len(acc))

# 1752253994 too low