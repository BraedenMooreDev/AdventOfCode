from aoclib import *
import math
from copy import deepcopy
DAY = 14
PART = 2

# a = get_example(DAY, 0)
a = get_input(DAY)
ans = 0

grid = []

def transpose(x):
	return list(map(list, zip(*x)))

for line in a:
    grid.append(list(line))

def printGrid(g):
	for row in g:
		print("".join(row))
	print()

def calcLoad(g):
	load = 0
	for y in range(len(g)):
		load += (len(g) - y) * g[y].count('O')
	return load

def tiltLeft(g):
	for i in range(len(g)):
		edge = 0
		num = 0
		for j in range(len(g[i]) + 1):
			if j == len(g[i]) or g[i][j] == "#":
				a = (len(grid) - edge) - num + 1
				b = (len(grid) - edge)
				g[i][edge:edge+num] = "O" * num
				num = 0
				edge = j + 1
			elif g[i][j] == "O":
				num += 1
				g[i][j] = "."
	return g

history = []
loop = []
loopStart = -1

def cycle(g, print=False):
	g = tiltLeft(transpose(g))
	g = tiltLeft(transpose(g))
	g = tiltLeft(transpose(g[::-1]))
	g = tiltLeft(transpose(g[::-1]))
	return transpose(transpose(g[::-1])[::-1])

for i in range(1_000_000_000):
	grid = cycle(grid)
	if loopStart == -1:
		if grid in history:
			loop = history[history.index(grid):]
			loopStart = i - len(loop)
			print("LOOP FOUND AT", i, "WITH SIZE", len(loop))
			break
		else:
			history.append(grid)

# for g in loop:
# 	printGrid(g)

grid = loop[((1_000_000_000 - loopStart) % len(loop)) - 1]

ans = calcLoad(grid)
submit(DAY, PART, int(ans))