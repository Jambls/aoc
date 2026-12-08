with open("inputsmall.txt") as f:
    seed = f.readline().split(' ')[1].strip()
    start = 100000000000000 + int(f.readline().split(' ')[2].strip())
    # start = int(f.readline().split(' ')[2].strip())
    length = int(f.readline().split(' ')[2].strip())

print(seed, start, length)

# def expand(ps, step, limit):
#     if len(ps) > limit: return ps
#     return expand(ps+ps[step-1:step+step-1][::-1], step+1, limit)
# result = expand(seed, 1, start+length)

ps = list(seed)
step = 1
lost = 0
while lost + len(ps) < start + length:
    # print(ps)
    ps.extend(ps[0:step][::-1])
    ps = ps[1:]
    lost += 1
    step += 1


# print(ps)
print(ps[start-1-lost:start+length-1-lost])

# 100,000,000,000,000