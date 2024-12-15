# Completed by Braeden Moore
# 2024-12-14T00:17:01.790954
import os, sys, re, copy
from functools import cache
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

w = 101
h = 103
time = 100

quad = [0, 0, 0, 0]

for robot in input:
    split = robot.split(" ")
    x, y = list(map(int, list(re.findall("-?\d+", split[0]))))
    dx, dy = list(map(int, list(re.findall("-?\d+", split[1]))))
    xT = (x + dx * time) % w
    yT = (y + dy * time) % h

    if xT < int(w / 2):
        if yT < int(h / 2):
            quad[0] += 1
        elif yT > int(h / 2):
            quad[1] += 1
    elif xT > int(w / 2):
        if yT < int(h / 2):
            quad[2] += 1
        elif yT > int(h / 2):
            quad[3] += 1
                    
ans = quad[0] * quad[1] * quad[2] * quad[3]

submit(DAY, PART, ans)