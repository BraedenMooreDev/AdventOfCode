# Completed by Braeden Moore
# 2024-12-08T00:26:58.016402
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

grid = []

antinodes = []

freqNodes = {}

for row in input:
    grid += [list(row)]

for y in range(len(input)):
    for x in range(len(input[0])):
        t = input[y][x]
        if t == ".":
            continue
        if t in freqNodes.keys():
            freqNodes[t] += [(x, y)]
        else:
            freqNodes[t] = [(x, y)]
            
            
def inBounds(pos):
    x = pos[0]
    y = pos[1]
    global input
    return x >= 0 and x < len(input[0]) and y >= 0 and y < len(input)

for freq, nodes in freqNodes.items():
    for i in range(len(nodes)):
        for j in range(len(nodes)):
            if i == j:
                continue
            a = nodes[i]
            b = nodes[j]
            dX = a[0] - b[0]
            dY = a[1] - b[1]
            if inBounds((a[0] + dX, a[1] + dY)):
                if (a[0] + dX, a[1] + dY) != b:
                    if not (a[0] + dX, a[1] + dY) in antinodes:
                        antinodes += [(a[0] + dX, a[1] + dY)]
                        ans += 1
                
for antinode in antinodes:
    if grid[antinode[1]][antinode[0]] == ".":
        grid[antinode[1]][antinode[0]] = "#"
        
# for row in grid:
#     print(''.join(row))
        
submit(DAY, PART, ans)