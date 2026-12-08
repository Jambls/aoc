input = ""
with open("input.txt") as f:
    input = list(f.readlines()[0].strip())

ref = "roygbv"
lengthord = "rvbgyo"
count = 0
current = 'r'

input.sort(key=lambda elt : lengthord.find(elt))

for elt in input:
    diff = (ref.find(elt) - ref.find(current) )% 6
    if diff == 0:
        diff = 6
    current = elt
    count += diff

print(count)