input = []
with open("inputsmall.txt") as f:
    for line in f:
        input.append(line.strip())

space = input.index("")
ranges = [x.split("-") for x in input[:space]]
ids = map(int, input[space+1:])
ranges = [[int(x[0]), int(x[1])] for x in ranges]

# fresh = {}
# for fresh_range in ranges:
#     start, stop = map(int, fresh_range.split("-"))
#     for i in range(start, stop+1):
#         fresh[i] = 1


total = 0
# for id in ids:
#     total += fresh.get(id, 0)



# print(total)