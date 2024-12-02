from aoclib import *
import math
from copy import deepcopy
DAY = 13
PART = 2

#a = get_example(DAY, 0)
a = get_input(DAY)
ans = 0

grids = []
grid = []
    
for line in a:
    if len(line) != 0:
        grid.append(line)
    else:
        grids.append(grid)
        grid = []

grids.append(grid)
grid = []

def transpose(x):
	return list(map(list, zip(*x)))

def scan(g, wrongCount):
	for i in range(len(g)-1):
		
		wrong = 0
		for j in range(len(g)):
			opp = i + 1 + (i - j)
			if opp in range(len(g)) and g[j] != g[opp]:
				for k in range(len(g[j])):
					if g[j][k] != g[opp][k]:
						wrong += 1

		if wrong == wrongCount:
			return i
		
	return None


for	grid in grids:
	
	row = scan(grid, 2)
	col = scan(transpose(grid), 2)
	
	if row is not None:
		ans += 100 * (row + 1)
	
    
	if col is not None:
		ans += (col+1)

submit(DAY, PART, ans)
