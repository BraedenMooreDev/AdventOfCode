# Completed by Braeden Moore
# 2024-12-13T23:35:07.501213
import os, sys, re, copy, numpy as np
from functools import cache
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

machines = []
btnA = None
btnB = None
prize = None

goodMachines = []

for i, l in enumerate(input):
    if i % 4 == 0:
        btnA = list(map(int, re.findall("\d+", l)))
    if i % 4 == 1:
        btnB = list(map(int, re.findall("\d+", l)))
    if i % 4 == 2:
        prize = list(map(int, re.findall("\d+", l)))
        machines += [[btnA, btnB, prize]]

for machine in machines:
    for a in range(101):        
        found = False
        xA = a * machine[0][0]
        yA = a * machine[0][1]
        for b in range(101):
            x = xA + b * machine[1][0]
            y = yA + b * machine[1][1]
                        
            if x == machine[2][0] and y == machine[2][1]:
                goodMachines += [machine, [a, b]]
                ans += 3 * a + b
                found = True
                break
        if found:
            break

submit(DAY, PART, ans)

# 27059 : WRONG (TOO LOW)