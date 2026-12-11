puzzle = []
with open("input.txt") as f:
    for line in f:
        puzzle.append(line.strip())

def process(accs, line):
    newacc = []
    # print(accs, line)
    for acc in accs:
        if '+' in line:
            num = int(line.split(' ')[4])
            newacc.append(acc - num)
        if '-' == line.split(' ')[3]:
            num = int(line.split(' ')[2])
            newacc.append(num - acc)
        if "if" in line:
            cond = line.split(' ')[7]
            num = int(line.split(' ')[8])
            if cond == '<' and not newacc[-1] < num or cond == '>' and not newacc[-1] > num :
                newacc.pop(-1)
            if cond == '<' and not acc < num or cond == '>' and not acc > num:
                newacc.append(acc) 
    return newacc
        


acc = [2026]
results = []
for line in puzzle[::-1]:
    print(line)
    acc = list(set(process(acc, line)))


print(acc)
print(len(acc))