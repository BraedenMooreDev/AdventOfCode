import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

# input = ["#^#",
#          "###",
#          "..."]

grid = []    
pos = None

for i in range(len(input)):
    grid += [list(input[i])]

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "^":
           pos = (x, y)
           grid[y][x] = 8
        elif grid[y][x] == ".":
            grid[y][x] = 0

def seeWall(x, y, dir):
    global grid
    while True:
        match dir:
            case 0:
                if y < 0:
                    return False
                if grid[y][x] == "#":
                    return True
                y -= 1
            case 1:
                if x >= len(grid[0]):
                    return False
                if grid[y][x] == "#":
                    return True
                x += 1
            case 2:
                if y >= len(grid):
                    return False
                if grid[y][x] == "#":
                    return True
                y +=1
            case 3:
                if x < 0:
                    return False
                if grid[y][x] == "#":
                    return True
                x -= 1

def checkLoop(g, x, y, dir):
    global ans
    visited = []
    while not [x, y, dir] in visited:
        print("\t", x, y, dir)
        match dir:
            case 0: # Up
                if y < 0:
                    print("Fail")
                    return False
                visited += [[x, y, dir]]
                if y - 1 >= 0 and g[y - 1][x] == "#":
                    dir = (dir + 1) % 4
                else:
                    y -= 1
            case 1: # Right
                if x >= len(g[0]):
                    print("Fail")
                    return False  
                visited += [[x, y, dir]]
                if x + 1 < len(g[0]) and g[y][x + 1] == "#":
                    dir = (dir + 1) % 4
                else:
                    x += 1
            case 2: # Down
                if y >= len(g):
                    print("Fail")
                    return False
                visited += [[x, y, dir]]
                if y + 1 < len(g) and g[y + 1][x] == "#":
                    dir = (dir + 1) % 4
                else:
                    y += 1
            case 3: # Left
                if x < 0:
                    print("Fail")
                    return False
                visited += [[x, y, dir]]
                if x - 1 >= 0 and g[y][x - 1] == "#":
                    dir = (dir + 1) % 4
                else:
                    x -= 1
    return True

dir = 0
turns = 0
obs = []
x, y = list(pos)

while True:
    match dir:
        case 0: # Up
            if y < 0:
                break
            if y - 1 >= 0:
                if grid[y - 1][x] == "#":
                    dir = (dir + 1) % 4
                    turns += 1
                    continue
                if (x, y - 1) != pos and seeWall(x, y, (dir + 1) % 4):
                    g = copy.deepcopy(grid)
                    g[y - 1][x] = "#"
                    if checkLoop(g, x, y, dir):
                        if not ((x, y - 1)) in obs:
                            print("Moving Up", x, y - 1)
                            obs.append((x, y - 1))
                grid[y - 1][x] |= 8
            y -= 1
                        
        case 1: # Right
            if x >= len(grid[0]):
                break
            if x + 1 < len(grid[0]):
                if grid[y][x + 1] == "#":
                    dir = (dir + 1) % 4
                    turns += 1
                    continue
                if (x + 1, y) != pos and seeWall(x, y, (dir + 1) % 4):
                    g = copy.deepcopy(grid)
                    g[y][x + 1] = "#"
                    if checkLoop(g, x, y, dir):
                        if not (x + 1, y) in obs:
                            print("Moving Right", x + 1, y)
                            obs.append((x + 1, y))
                grid[y][x + 1] |= 4
            x += 1
                            
        case 2: # Down
            if y >= len(grid):
                break
            if y + 1 < len(grid):
                if grid[y + 1][x] == "#":
                    dir = (dir + 1) % 4
                    turns += 1
                    continue
                if (x, y + 1) != pos and seeWall(x, y, (dir + 1) % 4):
                    g = copy.deepcopy(grid)
                    g[y + 1][x] = "#"
                    if checkLoop(g, x, y, dir):
                        if not (x, y + 1) in obs:
                            print("Moving Down", x, y + 1)
                            obs.append((x, y + 1))
                grid[y + 1][x] |= 2       
            y += 1
            
        case 3: # Left
            if x < 0:
                break
            if x - 1 >= 0:
                if grid[y][x - 1] == "#":
                    dir = (dir + 1) % 4
                    turns += 1
                    continue
                if (x - 1, y) != pos and seeWall(x, y, (dir + 1) % 4):
                    g = copy.deepcopy(grid)
                    g[y][x - 1] = "#"
                    if checkLoop(g, x, y, dir):
                        if not (x - 1, y) in obs:
                            print("Moving Left", x - 1, y)
                            obs.append((x - 1, y))
                grid[y][x - 1] |= 1
            x -= 1
                            
# for o in obs:
#     grid[o[1]][o[0]] = "O"

# for i in grid:
#     for j in i:
#         if isinstance(j, int):
#             print("{:04b}".format(j), end=" ")
#         else:
#             print(" " + j, end="")
#             print(j + " ", end=" ")
#     print()

ans = len(obs)
    
submit(DAY, PART, ans)

# 1478 : WRONG (TOO HIGH)