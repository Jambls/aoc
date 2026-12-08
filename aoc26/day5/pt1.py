input = []
with open("input.txt") as f:
    for line in f:
        input.append(line)
buttons = [elt[1:-1] for elt in input[0].strip().split()]

def process(num, op):
    if op == 'bksp':
        if len(str(num)) == 1:
            return 0
        else:
            return int(str(num)[:-1])
    if op == 'oct':
        return int(str(oct(num))[2:])
    if '->' in op:
        left = op[0]
        right = op [-1]
        lstnum = list(str(num))
        for i in range(len(lstnum)):
            if lstnum[i] == left:
                lstnum[i] = right
        return int(''.join(lstnum))
    if '/' in op:
        divisor = int(op[-1])
        return num // divisor
    if '*' in op:
        multiplier = int(op[-1])
        return num * multiplier
    # else case, append
    if num == 0:
        return int(op)
    else:
        return int(str(num) + op)
    

nums = {}
for a in buttons:
    for b in buttons:
        for c in buttons:
            output  = process(process(process(0, a), b), c)
            if output in nums:
                nums[output] += 1
            else:
                nums[output] = 1

total = sum([key for key in nums])
print(total)