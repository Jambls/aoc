puzzle = []
with open("inputsmall.txt") as f:
    for line in f:
        puzzle.append(line.strip())

def process(accs, line):
    newacc = []
    # print(accs, line)
    
    if "if" in line:
        cond = line.split(' ')[7]
        num = int(line.split(' ')[8])
        for acc in accs:
            if '+' in line:
                num = int(line.split(' ')[4])
                temp = acc - num
            if '-' == line.split(' ')[3]:
                num = int(line.split(' ')[2])
                temp = num - acc
            if not(cond == '<' and not temp < num or cond == '>' and not temp > num ):
                newacc.append(temp)
                
            if cond == '<' and not acc < num or cond == '>' and not acc > num:
                newacc.append(acc)
    else:
        if '+' in line:
            num = int(line.split(' ')[4])
            for acc in accs:
                newacc.append(acc - num)
        if '-' == line.split(' ')[3]:
            num = int(line.split(' ')[2])
            for acc in accs:
                newacc.append(num - acc)
    return newacc
        


acc = [2026]
results = []
for line in puzzle[::-1]:
    print(line)
    acc = list(set(process(acc, line)))


print(acc)
print(len(acc))