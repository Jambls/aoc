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
    print(line)
        
acc = 2026
for line in puzzle:
    acc = process(acc, line)

print(acc)