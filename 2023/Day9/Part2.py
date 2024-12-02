from aoclib import *
import math

DAY = 8
PART = 2

#a = get_example(DAY, 2)
a = get_input(DAY)

ans = 0

nav = list(a[0])

curr = []
step = []
hits = []
loopLen = []

network = {}

for line in a[2:]:
    k, v = line.split(" = ")

    if k[-1] == 'A':
        curr.append(k)
        step.append(0)
        hits.append([])
        loopLen.append(0)

    network[k] = v[1:-1].split(", ")

##print(curr, step, network)

while True:

    success = True
    for i in range(len(curr)):

        if loopLen[i] != 0:
            continue

        if nav[step[i] % len(nav)] == 'L':
            curr[i] = network[curr[i]][0]
        else:
            curr[i] = network[curr[i]][1]
        step[i] += 1
        
        if curr[i][-1] == 'Z':
            loopLen[i] = step[i]
            
            if step[0] == step[i]:
                success &= True
        else:
            success &= False
    if success:
        break

print(loopLen)
ans = math.lcm(*loopLen)

    
submit(DAY, PART, ans)
