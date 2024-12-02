from aoclib import *
import math
from copy import deepcopy
DAY = 16
PART = 2

# a = get_example(DAY, 0)
a = get_input(DAY)
ans = 0

energized = {}

def moveBeam(x,y,d):
	global a, energized
	while True:
		if x < 0 or y < 0 or x >= len(a[0]) or y >= len(a):
			return
		coord = str(x)+","+str(y)
		if coord in energized:
			if d in energized[coord]:
				return
			else:
				energized[coord] += d
		else:
			energized[coord] = d
		
		tile = a[y][x]
		if tile == ".":
			pass
		elif tile == "-" and d in "LR":
			pass
		elif tile == "|" and d in "UD":
			pass
		elif tile == "-" and d in "UD":
			moveBeam(x-1,y,"L")
			moveBeam(x+1,y,"R")
			return
		elif tile == "|" and d in "LR":
			moveBeam(x,y+1,"D")
			moveBeam(x,y-1,"U")
			return
		elif tile == "\\" and d == "R":
			moveBeam(x,y+1,"D")
			return
		elif tile == "\\" and d == "L":
			moveBeam(x,y-1,"U")
			return
		elif tile == "\\" and d == "U":
			moveBeam(x-1,y,"L")
			return
		elif tile == "\\" and d == "D":
			moveBeam(x+1,y,"R")
			return
		elif tile == "/" and d == "R":
			moveBeam(x,y-1,"U")
			return
		elif tile == "/" and d == "L":
			moveBeam(x,y+1,"D")
			return
		elif tile == "/" and d == "U":
			moveBeam(x+1,y,"R")
			return
		elif tile == "/" and d == "D":
			moveBeam(x-1,y,"L")
			return
		
		if d == "R":
			x += 1
		elif d == "L":
			x -= 1
		elif d == "U":
			y -= 1
		elif d == "D":
			y += 1

most_energized = len(energized)

for x in range(len(a[0])):
	energized = {}
	moveBeam(x, 0, "D")
	most_energized = max(most_energized, len(energized))
	energized = {}
	moveBeam(x, len(a) - 1, "U")
	most_energized = max(most_energized, len(energized))

for y in range(len(a)):
	if y != 0:
		energized = {}
		moveBeam(0, y, "R")
		most_energized = max(most_energized, len(energized))
	energized = {}
	moveBeam(len(a[0]) - 1, y, "L")
	most_energized = max(most_energized, len(energized))

ans = most_energized
submit(DAY, PART, int(ans))