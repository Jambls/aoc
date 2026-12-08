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


    if 'between' in line:
        others = line.strip().split(' ')[3:6:2]
        if others[0] in map and others[1] in map:
            others = [map[x] for x in others]
            avg = ((others[0][0] + others[1][0])//2 , (others[0][1] + others[1][1])//2)
            map[addr] = avg

print(len(map))

mapsize = 0
while len(map) > mapsize:
    mapsize = len(map)
    for elt in queue:
        process(elt)

print(len(map))
print(map['SHOVEL'])