# Completed by Braeden Moore
# 2024-12-04T00:16:27.644977
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

grid = []

for i in input:
    grid += [i]
    print(''.join(i))

def scanDir(x, y, dx, dy, s):
    if len(s) == 0:
        return True
    if x >= 0 and x < len(grid[0]) and y >= 0 and y < len(grid) and grid[y][x] == s[0]:
        return scanDir(x + dx, y + dy, dx, dy, s[1:])
    else:
        return False
    
    
for y in range(len(grid)):
    for x in range(len(grid[0])):
        s = "XMAS"
        if scanDir(x, y, 0, -1, s): ans += 1
        if scanDir(x, y, 1, -1, s): ans += 1
        if scanDir(x, y, 1, 0, s): ans += 1
        if scanDir(x, y, 1, 1, s): ans += 1
        if scanDir(x, y, 0, 1, s): ans += 1
        if scanDir(x, y, -1, 1, s): ans += 1
        if scanDir(x, y, -1, 0, s): ans += 1
        if scanDir(x, y, -1, -1, s): ans += 1
    
submit(DAY, PART, ans)