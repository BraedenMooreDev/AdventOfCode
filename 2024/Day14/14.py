import os, sys, re, copy, time
from functools import cache
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_example(DAY)
# input = ["......1...",
#          ".....1.1..",
#          "....1...1.",
#          "...1.....1",
#          "..........",
#          "..........",
#          ".........."]
ans = 0

w = 10
h = 7

robot = []
quad = [0, 0, 0, 0]

def isTree():
    pos = [(r[0], r[1]) for r in robot]
    pos = [(6,0),(5,1),(7,1),(4,2),(8,2),(3,3),(9,3)]
    for r in pos:
        tree = True
        x, y = list(r)
        for level in range(3):
            if not (x + level, y + level) in pos or not (x - level, y + level) in pos:
                tree = False
                break
        if tree:
            return r
    return None

def display():
    pos = [(r[0], r[1]) for r in robot]
    for y in range(h + 1):
        for x in range(w + 1):
            if (x, y) in pos:
                print("1", end="")
            else:
                print(".", end="")
        print()
    print()

def step():
    for i, r in enumerate(robot):
        robot[i][0] = (r[0] + r[2]) % w
        robot[i][1] = (r[1] + r[3]) % h



for r in input:
    split = r.split(" ")
    x, y = list(map(int, list(re.findall("-?\d+", split[0]))))
    dx, dy = list(map(int, list(re.findall("-?\d+", split[1]))))
    robot += [[x, y, dx, dy]]
                    
while True:
    if not isTree() is None:
        display()
        break
    step()
    ans += 1

submit(DAY, PART, ans)