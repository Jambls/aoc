data = {}
with open("input.txt") as f:
    for line in f:
        num = int(line.strip())
        if num in data:
            data[num] = data[num] +1
        else:
            data[num] = 1

ordered = []
for num in data:
    ordered.append([num, data[num]])

ordered.sort(key=lambda a : a[1], reverse=True)
print (ordered[0][0]*ordered[1][0]*ordered[2][0])


