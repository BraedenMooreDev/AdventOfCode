from aoclib import *
DAY = 8
PART = 1

##a = get_example(DAY, 1)
a = get_input(DAY)
ans = 0

nav = list(a[0])
step = 0

network = {}

for line in a[2:]:
    k, v = line.split(" = ")

    network[k] = v[1:-1].split(", ")

curr = "AAA"

while curr != "ZZZ":
    if nav[step % len(nav)] == 'L':
        curr = network[curr][0]
    else:
        curr = network[curr][1]

    step += 1

print(step)
ans = step
    
submit(DAY, PART, ans)
