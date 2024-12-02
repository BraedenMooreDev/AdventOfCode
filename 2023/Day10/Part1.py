from aoclib import *
import math
DAY = 10
PART = 1

##a = get_example(DAY, 4)
a = get_input(DAY)
ans = 0

grid = []
start = ()
network = {}


for y in range(len(a)):
    row = []
    for x in range(len(a[y])):
        row.append(a[y][x])
        if a[y][x] == 'S':
            start = (x,y)
        if a[y][x] != '.':
            network[(x,y)] = []
    grid.append(row)

    
for pipe in network.keys():
    x = pipe[0]
    y = pipe[1]

    if (grid[y][x] == "S"):
        if (y > 0 and (grid[y-1][x] == "|" or grid[y-1][x] == "F" or grid[y-1][x] == "J")):
            network[pipe].append((x,y-1))
        if (x < len(grid[y]) - 1 and (grid[y][x+1] == "-" or grid[y][x+1] == "7" or grid[y][x+1] == "J")):
            network[pipe].append((x+1,y))
        if (y < len(grid) - 1 and (grid[y+1][x] == "|" or grid[y+1][x] == "J" or grid[y+1][x] == "L")):
            network[pipe].append((x,y+1))
        if (x > 0 and (grid[y][x-1] == "-" or grid[y][x-1] == "L" or grid[y][x-1] == "F")):
            network[pipe].append((x-1,y))
    elif (grid[y][x] == "|"):
        if (y > 0): network[pipe].append((x,y-1))
        if (y < len(grid) - 1): network[pipe].append((x,y+1))
    elif (grid[y][x] == "-"):
        if (x < len(grid[y]) - 1): network[pipe].append((x+1,y))
        if (x > 0): network[pipe].append((x-1,y))
    elif (grid[y][x] == "F"):
        if (x < len(grid[y]) - 1): network[pipe].append((x+1,y))
        if (y < len(grid) - 1): network[pipe].append((x,y+1))
    elif (grid[y][x] == "7"):
        if (y < len(grid) - 1): network[pipe].append((x,y+1))
        if (x > 0): network[pipe].append((x-1,y))
    elif (grid[y][x] == "J"):
        if (y > 0): network[pipe].append((x,y-1))
        if (x > 0): network[pipe].append((x-1,y))
    elif (grid[y][x] == "L"):
        if (y > 0): network[pipe].append((x,y-1))
        if (x < len(grid[y]) - 1): network[pipe].append((x+1,y))

##print(start, network)
path = []
curr = start
step = 0


while True:
##    print(curr, " | ", path)
    for pipe in network[curr]:
        if step == 0:
            path.append(curr)
            curr = pipe
            step += 1
            break
        elif pipe != path[step - 1]:
            path.append(curr)
            curr = pipe
            step += 1
            break
            
    if curr == start:
        break

##print(step, path)

ans = math.floor(step / 2)

submit(DAY, PART, ans)
