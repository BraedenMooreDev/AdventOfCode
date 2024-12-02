from aoclib import *
DAY = 5
PART = 2

a = get_example(DAY)
ans = 0

seeds = list(map(lambda x: int(x), a[0].split(" ")[1:]))
stages = []

stage = -1

for seed in seeds:
    stages.append(0)

for line in a[2:]:
    if "to" in line:
        stage += 1
        for i in range(len(seeds)):
            stages[i] = stage
        continue

    if len(line) == 0:
        continue

##    print(line)
    r = list(map(lambda x: int(x), line.split(" ")))

    for i in range(len(seeds)):
        if stages[i] == stage:
            if seeds[i] >= r[1] and seeds[i] < r[1] + r[2]:
                seeds[i] += r[0] - r[1]
                stages[i] += 1
##    print(stage, seeds, stages)

print(seeds)
minLoc = seeds[0]

for seed in seeds:
    if seed < minLoc:
        minLoc = seed

ans = minLoc

submit(DAY, PART, ans)
