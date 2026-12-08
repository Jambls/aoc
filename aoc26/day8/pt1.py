with open("input.txt") as f:
    seed = f.readline().split(' ')[1].strip()
    start = int(f.readline().split(' ')[2].strip())
    length = int(f.readline().split(' ')[2].strip())

print(seed, start, length)

def expand(ps, step, limit):
    if len(ps) > limit: return ps
    return expand(ps+ps[step-1:step+step-1][::-1], step+1, limit)
result = expand(seed, 1, start+length)
print(result)
print(result[start-1:start+length-1])