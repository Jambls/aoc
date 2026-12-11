puzzle = []
with open("input.txt") as f:
    for line in f:
        puzzle.append(line.strip())

def process(acc, line):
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
        


acc = 2026
result = 0
location = 0
while result != 2026:
    acc = location
    for line in puzzle[::-1]:
        acc = process(acc, line)
    result = acc
    location += 1
print(location)


print(acc)
print(len(acc))