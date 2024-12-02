from aoclib import *
import math
DAY = 11
PART = 1

a = get_example(DAY, 0)
##a = get_input(DAY)
ans = 0

grid = []
stars = []
allX = []
allY = []

def dist(a, b):
    Ax = a[0]
    Ay = a[1]

    Bx = b[0]
    By = b[1]

    return abs(Ax - Bx) + abs(Ay - By)

for y in range(len(a)):
    row = []
    for x in range(len(a[y])):
        row.append(a[y][x])
        if (a[y][x] == "#"):
            allX.append(x)
            allY.append(y)            
    grid.append(row)

offX = 0
offY = 0

for row in grid:
    print("".join(row))
print()

for posY in range(len(grid)):
    if posY not in allY:
##        print(posY)
        grid.insert(posY + offY, list('-'*len(grid[0])))
        offY += 1

for row in grid:
    print("".join(row))
print()

for posX in range(len(a[0])):
    if posX not in allX:
##        print(posX)
        for y in range(len(grid)):
            grid[y].insert(posX + offX, '|')
        offX += 1

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            stars.append((x,y))
            grid[y][x] = str(len(stars))

for row in grid:
    print("".join(row))
print()

for i in range(len(stars)):
    a = stars[i]
    for j in range(i, len(stars)):
        b = stars[j]
        d = dist(a,b)
##        print(i+1, ":", a, j+1, ":", b, d)
        ans += d
        
submit(DAY, PART, ans)
