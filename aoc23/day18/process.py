plan = []
with open("inputsmall.txt") as f:
    for line in f:
        plan.append([line.split()[0], int(line.split()[1])])

print(plan)