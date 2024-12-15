# Completed by Braeden Moore
# 2024-12-06T00:28:13.577800
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

grid = []

def move(x, y, dir):
    global ans, grid
    match dir:
        case 0: # Up
            if y < 0:
                return True
            wall = None
            for i in range(0, y + 1):
                if grid[y - i][x] == "#":
                    wall = i - 1
                    break
                else:
                    if grid[y - i][x] != "X":
                        grid[y - i][x] = "X"
                        ans += 1
            if wall != None:
                return move(x, y - wall, (dir + 1) % 4)
        case 1: # Right
            if x + 1 >= len(grid[0]):
                return True
            wall = None
            for i in range(0, len(grid[0]) - x):
                if grid[y][x + i] == "#":
                    wall = i - 1
                    break
                else:
                    if grid[y][x + i] != "X":
                        grid[y][x + i] = "X"
                        ans += 1
            if wall != None:
                return move(x + wall, y, (dir + 1) % 4)
        case 2: # Down
            if y + 1 >= len(grid):
                return True
            wall = None
            for i in range(0, len(grid) - y):
                if grid[y + i][x] == "#":
                    wall = i - 1
                    break
                else:
                    if grid[y + i][x] != "X":
                        grid[y + i][x] = "X"
                        ans += 1
            if wall != None:
                return move(x, y + wall, (dir + 1) % 4)
        case 3: # Left
            if x < 0:
                return True
            wall = None
            for i in range(0, x + 1):
                if grid[y][x - i] == "#":
                    wall = i - 1
                    break
                else:
                    if grid[y][x - i] != "X":
                        grid[y][x - i] = "X"
                        ans += 1
            if wall != None:
                return move(x - wall, y, (dir + 1) % 4)
pos = None

for i in range(len(input)):
    grid.append(list(input[i]))

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "^":
           pos = (x, y)
           break
    if pos != None:
        break
     
move(pos[0], pos[1], 0)
    
# for i in grid:
#     print(i)
    
submit(DAY, PART, ans)