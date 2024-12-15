# Completed by Braeden Moore
# 2024-12-12T01:23:56.618244
import os, sys, re, copy
from functools import cache
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

allRegions = {}

def getLeft(x, y):
    if x > 0:
        return (x - 1, y)
    return None

def getRight(x, y):
    if x < len(input[0]) - 1:
        return (x + 1, y)
    return None        

def getUp(x, y):
    if y > 0:
        return (x, y - 1)
    return None

def getDown(x, y):
    if y < len(input) - 1:
        return (x, y + 1)
    return None

for y, line in enumerate(input):
    for x, c in enumerate(line):
        if c in allRegions:
            regions = allRegions[c]
            found = False
            for i, region in enumerate(regions):
                if getLeft(x, y) in region:
                    allRegions[c][i] += [(x, y)]
                    found = True
                    break
                if getUp(x, y) in region:
                    allRegions[c][i] += [(x, y)]
                    found = True
                    break
                if getRight(x, y) in region:
                    allRegions[c][i] += [(x, y)]
                    found = True
                    break
                if getDown(x, y) in region:
                    allRegions[c][i] += [(x, y)]
                    found = True
                    break
            if not found:
                allRegions[c] += [[(x, y)]]
        else:
            allRegions[c] = [[(x, y)]]
  
beforeCollapse = None
    
while not beforeCollapse == allRegions:
    beforeCollapse = copy.deepcopy(allRegions)
    for letter in allRegions:
        for i, regionA in enumerate(allRegions[letter]):
            combined = False
            for j, regionB in enumerate(allRegions[letter]):
                if i == j:
                    continue
                for tile in regionA:
                    x, y = list(tile)
                    if getLeft(x, y) in regionB or getUp(x, y) in regionB or getRight(x, y) in regionB or getDown(x, y) in regionB:
                        allRegions[letter][j] += regionA
                        allRegions[letter].pop(i)
                        combined = True
                        break
                if combined:
                    break
            if combined:
                continue

def perimeter(region):
    perimeter = 0
    for tile in region:
        x, y = list(tile)
        if not getLeft(x, y) in region:
            perimeter += 1
        if not getUp(x, y) in region:
            perimeter += 1
        if not getRight(x, y) in region:
            perimeter += 1
        if not getDown(x, y) in region:
            perimeter += 1
    return perimeter

dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def add(tile, dir):
    return (tile[0] + dir[0], tile[1] + dir[1])

checkedTiles = []

def sides(region, tile, look):
    global checkedTiles
    x, y = list(tile)
    if (tile, look) in checkedTiles:
        return 0
    checkedTiles += [(tile, look)]
    if add(tile, dirs[look]) in region:
        return sides(region, add(tile, dirs[look]), (look - 1) % 4) + 1
    elif add(tile, dirs[(look + 1) % 4]) in region:
        return sides(region, add(tile, dirs[(look + 1) % 4]), look)
    else:
        return sides(region, tile, (look + 1) % 4) + 1

def allSides(region):
    totalSides = 0
    for tile in region:
        x, y = list(tile)
        for d in range(len(dirs)):
            if not add(tile, dirs[d]) in region:
                totalSides += sides(region, tile, d)
                break
    return totalSides

for letter in allRegions:
    # print(letter, " [", len(allRegions[letter]), "Regions]", end =": ")
    for region in allRegions[letter]:
        area = len(region)
        side = allSides(region)
        # print(area, " * ", side, " = ", area * side)        
        ans += area * side

submit(DAY, PART, ans)