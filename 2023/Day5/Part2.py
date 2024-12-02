from aoclib import *
DAY = 5
PART = 2

a = get_input(DAY)
ans = 0

seeds = []
pair = [0]
stage = -1

for num in list(map(lambda x: int(x), a[0].split(" ")[1:])):
    if len(pair) == 1:
        pair.append(num)
    else:
        pair.append(num)
        seeds.append(pair)
        pair = [0]


for line in a[2:]:
    if len(line) == 0:
        continue
    if "to" in line:
        stage += 1
        for seed in seeds:
            seed[0] = stage
        continue

    mapping = list(map(lambda x: int(x), line.split(" ")))

    for i in range(len(seeds)):
        if seeds[i][0] == stage:
            seedLow = seeds[i][1]
            seedHigh = seedLow + seeds[i][2]

            inLow = mapping[1]
            inHigh = inLow + mapping[2]

            outDiff = mapping[0] - mapping[1]
        
            if seedLow >= inLow and seedLow < inHigh and seedHigh >= inLow and seedHigh <= inHigh: #Contained in mapping
                seeds[i][0] += 1
                seeds[i][1] += outDiff
                
            elif seedLow >= inLow and seedLow <= inHigh: #Overlap Right Side
                newSeed = []
                newSeed.append(seeds[i][0])
                newSeed.append(inHigh)
                newSeed.append(seedHigh - inHigh)
                seeds.append(newSeed)

                seeds[i][0] += 1
                seeds[i][1] += outDiff
                seeds[i][2] = inHigh - seedLow

            elif seedHigh >= inLow and seedHigh <= inHigh: #Overlap Left Side
                newSeed = []
                newSeed.append(seeds[i][0])
                newSeed.append(seedLow)
                newSeed.append(inLow - seedLow)
                seeds.append(newSeed)

                seeds[i][0] += 1
                seeds[i][1] = inLow + outDiff
                seeds[i][2] = seedHigh - inLow

            elif seedLow < inLow and seedHigh > inHigh: #Seed range is larger than mapping range, overlap on both sides
                newSeed = []
                newSeed.append(seeds[i][0])
                newSeed.append(seedLow)
                newSeed.append(inLow - seedLow)
                seeds.append(newSeed)

                newSeed = []
                newSeed.append(seeds[i][0])
                newSeed.append(inHigh)
                newSeed.append(seedHigh - inHigh)
                seeds.append(newSeed)

                seeds[i][0] += 1
                seeds[i][1] = inLow + outDiff
                seeds[i][2] = mapping[2]


ans = seeds[0][1]

for seed in seeds:
    if seed[1] < ans:
        ans = seed[1]

submit(DAY, PART, ans)
