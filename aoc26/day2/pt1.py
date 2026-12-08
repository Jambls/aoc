input = ""
with open("input.txt") as f:
    input = f.readlines()[0].strip()

ref = "roygbvroygvb"
count = 0
current = 'r'
for elt in input:
    diff = (ref.find(elt) - ref.find(current) )% 6
    if diff == 0:
        diff = 6
    current = elt
    count += diff

print(count)