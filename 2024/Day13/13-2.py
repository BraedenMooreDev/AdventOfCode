# Completed by Braeden Moore
# 2024-12-13T23:56:26.711894
import os, sys, re, copy, numpy as np
from functools import cache
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

machines = []
btnA = None
btnB = None
prize = None

goodMachines = []

def isclose(a, b, rel_tol=1e-15, abs_tol=0.0):
    return abs(a-b) <= max(rel_tol * max(abs(a), abs(b)), abs_tol)

def is_integer(fl):
    return isclose(fl, round(fl))

for i, l in enumerate(input):
    if i % 4 == 0:
        btnA = list(map(int, re.findall("\d+", l)))
    if i % 4 == 1:
        btnB = list(map(int, re.findall("\d+", l)))
    if i % 4 == 2:
        prize = list(map(int, re.findall("\d+", l)))
        machines += [[btnA, btnB, prize]]

for machine in machines:
    a = np.array([[machine[0][0], machine[1][0]], [machine[0][1], machine[1][1]]])
    machine[2][0] += 10000000000000
    machine[2][1] += 10000000000000
    b = np.array(machine[2])
    s = np.linalg.solve(a, b)
    if is_integer(s[0]) and is_integer(s[1]) and s[0] > 0 and s[1] > 0:
        ans += 3 * round(s[0]) + round(s[1])
        goodMachines += [machine + [[round(s[0]), round(s[1])]]]
        # print(machine + [[round(s[0]), round(s[1])]], s)

submit(DAY, PART, ans)

# 27059 : WRONG (TOO LOW)

# 156371356907464 : WRONG (TOO HIGH)