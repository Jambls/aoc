import math

with open("input.txt") as f:
    seed = f.readline().split(' ')[1].strip()
    start = 100000000000000 + int(f.readline().split(' ')[2].strip())
    # start = int(f.readline().split(' ')[2].strip())
    length = int(f.readline().split(' ')[2].strip())

print(seed, start, length)

def expand(ps, step, limit):
    if len(ps) > limit: return ps
    return expand(ps+ps[step-1:step+step-1][::-1], step+1, limit)
# result = expand(seed, 1, start+length)

# ps = list(seed)
# step = 1
# lost = 0
# while lost + len(ps) < start + length:
#     # print(ps)
#     ps.extend(ps[0:step][::-1])
#     ps = ps[1:]
#     lost += 1
#     step += 1


# print(ps)
# print(ps[start-1-lost:start+length-1-lost])

# 100,000,000,000,000

# count = math.floor((math.sqrt(8*start+1)-1)/2)
# print(count)
# print(((2*count+1)**2-1)/8)
# 14142135.123735202
# start = 0
# length = 20
result = []
seedoffset = len(seed) -1
for i in range(length):
    position = start -1 + i
    while position >= len(seed):
        count = math.ceil((math.sqrt(8*(position - seedoffset)+1)-1)/2) 
        trnum = int(((2*count+1)**2-1)/8)
        # print(position, position - seedoffset, count, trnum)
        position = count -1 - (position - seedoffset - trnum)
    result.append(position)

# print(result)
print("".join(seed[i] for i in result))
# print("count", math.ceil((math.sqrt(8*2+1)-1)/2))
# print("trnum", int(((2*2+1)**2-1)/8))
# 2-1 + 2 - (5-3)