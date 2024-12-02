from aoclib import *
import math
DAY = 11
PART = 2

##a = get_example(DAY, 0)
a = get_input(DAY)
ans = 0

expand = 1_000_000 - 1
stars = []
allX = []
allY = []
newStars = []

def dist(a, b):
    Ax = a[0]
    Ay = a[1]

    Bx = b[0]
    By = b[1]

    return math.fabs(Ax - Bx) + math.fabs(Ay - By)

for y in range(len(a)):
    for x in range(len(a[y])):
        if (a[y][x] == "#"):
            allX.append(x)
            allY.append(y)
            stars.append((x,y))
            newStars.append((x,y))

offX = 0
offY = 0

##print(newStars)
for posY in range(len(a)):
    if posY not in allY:
        offY += expand
##        print(posY, offY)
    for i in range(len(stars)):
        if posY == stars[i][1]:
##            print(newStars[i])
            newStars[i] = (newStars[i][0], newStars[i][1] + offY)
##            print(newStars[i])
##            print()

for posX in range(len(a[0])):
    if posX not in allX:
        offX += expand
##        print(posX, offX)
    for i in range(len(stars)):
        if posX == stars[i][0]:
##            print(newStars[i])
            newStars[i] = (newStars[i][0] + offX, newStars[i][1])
##            print(newStars[i])
##            print()
##print(newStars)

for i in range(len(newStars)):
    a = newStars[i]
    for j in range(i, len(newStars)):
        b = newStars[j]
        d = dist(a,b)
        ans += d
        
submit(DAY, PART, int(ans))
