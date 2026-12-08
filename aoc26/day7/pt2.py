full_input = []
map = {}
queue = []
with open("input.txt") as f:
    for line in f:
        full_input.append(line.strip())
        # if line.split(' ')[0] in input:
        #     print(line, input[line.split(' ')[0]])
        if 'at' in line:
            map[line.split(' ')[0]] = tuple([int(x) for x in line.split('at ')[1].strip().split(',')])
        else:
            queue.append(line)

def process(line):
    addr = line.split(' ')[0]
    if "from" in line:
        other = line.split(' ')[-1].strip()
        offset = [int(x if '+' not in x else x[1:]) for x in line.split(' ')[2].split(',')]
        if other in map:
            map[addr] = (map[other][0] + offset[0], map[other][1] + offset[1])
        elif addr in map and other not in map:
            map[other] = (map[addr][0] - offset[0], map[addr][1] - offset[1])

    if 'between' in line:
        others = line.strip().split(' ')[3:6:2]
        if others[0] in map and others[1] in map:
            others = [map[x] for x in others]
            avg = ((others[0][0] + others[1][0])//2 , (others[0][1] + others[1][1])//2)
            map[addr] = avg
        elif addr in map and others[0] in map and others[1] not in map:
            avg = map[addr]
            known = map[others[0]]
            unknown = (2*avg[0]-known[0], 2*avg[1]-known[1])
            map[others[1]] = unknown
        elif addr in map and others[1] in map and others[0] not in map:
            avg = map[addr]
            known = map[others[1]]
            unknown = (2*avg[0]-known[0], 2*avg[1]-known[1])
            map[others[0]] = unknown
        elif addr in map and others[0] not in map and others[1] not in map:
            for line2 in queue:
                if 'from' in line2:
                    addr2 = line2.split(' ')[0]
                    other2 = line2.split(' ')[-1].strip()
                    offset = [int(x if '+' not in x else x[1:]) for x in line2.split(' ')[2].split(',')]
                    if addr2 == others[0] and other2 == others[1] or addr2 == others[1] and other2 == others[0]:
                        map[addr2] = (offset[0]//2 + map[addr][0], offset[1]//2 + map[addr][1])
                        map[other2] = (map[addr][0] - offset[0]//2, map[addr][1] - offset[1]//2)
                    

print(len(full_input))

mapsize = 0
while len(map) > mapsize:
    print(len(map) - mapsize)
    mapsize = len(map)
    for elt in queue:
        process(elt)
    # for i in range(len(queue)-1, -1, -1):
    #     if process(queue[i]):
    #         queue.pop(i)

print(len(map))
print('X' in map)
# print(map)
# print(queue)
with open("queue.txt", 'w') as f:
    for line in queue:
        f.write(line)
