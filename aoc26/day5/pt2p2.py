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
    


def cascade(buttons, nums, num, count):
    if count == 0:
        return
    for button in buttons:
        result = process(num, button)
        if len(str(result)) < 4:
            if result in nums:
                nums[result] +=1
            else:
                nums[result] = 1
            cascade(buttons, nums, result, count -1)




main = {}
temp = [0]
# for button in buttons:
#     temp.append(process(0, button))
# temp = list(set(temp))
while (len(temp) > 0):
    for num in temp:
        main[num] = 1
    oldtemp = temp
    temp = []
    for num in oldtemp:
        for button in buttons:
            result = process(num, button)
            if result not in main and len(str(result)) < 5:
                temp.append(result)
        temp = list(set(temp))




total = sum([key for key in main])
print(total)