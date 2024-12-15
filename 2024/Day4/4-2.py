# Completed by Braeden Moore
# 2024-12-04T00:27:36.867819
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

grid = []

for i in input:
    grid += [i]

def scanDir(x, y, dx, dy, s):
    if x >= 0 and x < len(grid[0]) and y >= 0 and y < len(grid) and grid[y][x] == s:
        if dx == 0 and dy == 0:
            return True
        if dx == -1 and dy == 0:
            return scanDir(x - 1, y - 1, 0, 0, "M") and scanDir(x - 1, y + 1, 0, 0, "M") and scanDir(x + 1, y - 1, 0, 0, "S") and scanDir(x + 1, y + 1, 0, 0, "S")
        if dx == 1 and dy == 0:
            return scanDir(x + 1, y - 1, 0, 0, "M") and scanDir(x + 1, y + 1, 0, 0, "M") and scanDir(x - 1, y - 1, 0, 0, "S") and scanDir(x - 1, y + 1, 0, 0, "S")
        if dx == 0 and dy == -1:
            return scanDir(x - 1, y - 1, 0, 0, "M") and scanDir(x + 1, y - 1, 0, 0, "M") and scanDir(x - 1, y + 1, 0, 0, "S") and scanDir(x + 1, y + 1, 0, 0, "S")
        if dx == 0 and dy == 1:
            return scanDir(x - 1, y + 1, 0, 0, "M") and scanDir(x + 1, y + 1, 0, 0, "M") and scanDir(x - 1, y - 1, 0, 0, "S") and scanDir(x + 1, y - 1, 0, 0, "S")
    else:
        return False
    
    
for y in range(len(grid)):
    for x in range(len(grid[0])):
        s = "A"
        if scanDir(x, y, 0, -1, s): ans += 1
        if scanDir(x, y, 1, 0, s): ans += 1
        if scanDir(x, y, 0, 1, s): ans += 1
        if scanDir(x, y, -1, 0, s): ans += 1
    
submit(DAY, PART, ans)