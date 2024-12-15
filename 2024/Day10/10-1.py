# Completed by Braeden Moore
# 2024-12-10T00:22:08.238277
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

grid = []
heads = {}

dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]

for i, line in enumerate(input):
    grid += [list(map(int, line))]
    for j, ch in enumerate(line):
        if int(ch) == 0:
            heads[(j, i)] = set()

def exploreTrail(head, coord, currHeight):
    global grid, dirs, heads
    x = coord[0]
    y = coord[1]

    if (y < 0 or y >= len(grid) or x < 0 or x >= len(grid[0])):
        return 0

    if currHeight == 9:
        heads[head].add((coord))

    onward = 0
    for dir in dirs:
        if y + dir[1] >= 0 and y + dir[1] < len(grid) and x + dir[0] >= 0 and x + dir[0] < len(grid[0]) and grid[y + dir[1]][x + dir[0]] == currHeight + 1:
            exploreTrail(head, (x + dir[0], y + dir[1]), currHeight + 1)
            
for headCoord in heads.keys():
    exploreTrail(headCoord, headCoord, 0)
       
for head in heads.values():
    ans += len(head)

submit(DAY, PART, ans)