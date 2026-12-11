data = []
with open("input.txt") as f:
    for line in f:
        data.extend(list(line.strip()))
data = [data]

def checker(line, pattern):
    for i in range(len(line)):
        if line[i] != '?' and line[i] != pattern[i%len(pattern)]:
            return False    
    return True

def condense(pattern, index):
    newpattern = pattern[0:index]
    for i in range(index, len(pattern)):
        if newpattern[i%index] == '?':
            newpattern[i%index] = pattern[i]
    return newpattern

total = 0
for line in data:
    pattern = line
    for i in range(1, len(line)):
        newpattern = condense(line, i)
        if checker(line, newpattern):
            pattern = newpattern
            break
    # print("".join(line), "".join(pattern))
    total += len(pattern)

print(total)
# 8028 too low
# 8155 too high
# 8101

