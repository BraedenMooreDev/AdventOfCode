from aoclib import *
import math
from copy import deepcopy
DAY = 15
PART = 2

# a = get_example(DAY, 0).split(",")
a = get_input(DAY).replace('\n', '').split(",")
ans = 0
grid = []

def transpose(x):
	return list(map(list, zip(*x)))

def printGrid(g):
	for row in g:
		print("".join(row))
	print()

def hash(str):
	val = 0
	for c in str:
		val += ord(c)

		val *= 17
		val %= 256
	return val

boxes = []
for i in range(256):
	boxes.append([])

def total():
	tot = 0
	for i in range(len(boxes)):
		for j in range(len(boxes[i])):
			tot += (1 + i) * (1 + j) * int(boxes[i][j].split(" ")[1])
	return tot

for step in a:
	if "=" in step:
		op = "="
		label, length = step.split("=")
		h = hash(label)
		inserted = False
		for lensId in range(len(boxes[h])):
			if label in boxes[h][lensId]:
				boxes[h][lensId] = label + " " + length
				inserted = True
				break
		if not inserted:
			boxes[h].append(label + " " + length)

	else:
		op = "-"
		label = step.replace("-", "")
		h = hash(label)
		toPop = -1
		for lensId in range(len(boxes[h])):
			if label in boxes[h][lensId]:
				toPop = lensId
				break
		if toPop != -1:
			boxes[h].pop(toPop)

ans = total()
submit(DAY, PART, int(ans))
#516638

#231984