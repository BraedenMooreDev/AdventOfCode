from aoclib import *
import math
DAY = 10
PART = 2

##a = get_example(DAY, 14)
a = get_input(DAY)
ans = 0

grid = []
start = ()
network = {}

def calcTurn(prev, curr):
    x = curr[0]
    y = curr[1]
    
    if (grid[y][x] == "F"):
        if (getDir(prev, curr) == (0,-1)):
            return 1
        else:
            return -1
    elif (grid[y][x] == "7"):
        if (getDir(prev, curr) == (1,0)):
            return 1
        else:
            return -1
    elif (grid[y][x] == "J"):
        if (getDir(prev, curr) == (0,1)):
            return 1
        else:
            return -1
    elif (grid[y][x] == "L"):
        if (getDir(prev, curr) == (-1,0)):
            return 1
        else:
            return -1
    else:
        return 0
    
def getDir(prev, curr):
    return (curr[0] - prev[0], curr[1] - prev[1])

def getSide(d, side): # Left -1 side 1 Right
    return (-1 * side * d[1], side * d[0])

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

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

path = []
curr = start
step = 0
avgTurn = 0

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
            avgTurn += calcTurn(curr, pipe)
            curr = pipe
            step += 1
            break
            
    if curr == start:
        break

##print(avgTurn)
floodStarts = []
avgTurn = math.floor(avgTurn/math.fabs(avgTurn))

for i in range(1, len(path)):
    prev = path[i - 1]
    curr = path[i]
    # Moving from A to B

    turn = calcTurn(prev, curr)
    d = getDir(prev, curr)
    
    p = []
    
    if (turn == 0): # Traveling straight
        if (avgTurn == 1): # Flood right
            p.append(add(curr, getSide(d, 1)))
        elif (avgTurn == -1): # Flood left
            p.append(add(curr, getSide(d, -1)))
    elif (turn == 1): # Turning right
        if (avgTurn == 1): # No flood needed
            pass
        elif (avgTurn == -1): # Flood left, forward & forward-left diagonal
            p.append(add(curr, getSide(d, -1)))
            p.append(add(curr, d))
            p.append(add(add(curr, d), getSide(d, -1)))
    elif (turn == -1): # Turning left
        if (avgTurn == 1): # Flood right, forward & forward-right diagonal
            p.append(add(curr, getSide(d, 1)))
            p.append(add(curr, d))
            p.append(add(add(curr, d), getSide(d, 1)))
        elif (avgTurn == -1): # No flood needed
            pass

##    print("-----")
##    print(curr, grid[curr[1]][curr[0]], d, turn)
##    print(p)
##    print()

    for point in p:
        if point not in floodStarts and point not in path and point[0] in range(len(grid[0])) and point[1] in range(len(grid)):
            floodStarts.append(point)
            grid[point[1]][point[0]] = "I"

flooded = []

def flood(p):
    if p not in flooded and p not in path and p[0] in range(len(grid[0])) and p[1] in range(len(grid)):
            flooded.append(p)
            grid[p[1]][p[0]] = "I"

            flood(add(p, (0,-1)))
            flood(add(p, (1,0)))
            flood(add(p, (0,1)))
            flood(add(p, (-1,0)))
        
for point in floodStarts:
    flood(point)

##for row in grid:
##    print("".join(row))

ans = len(flooded)

submit(DAY, PART, ans)
