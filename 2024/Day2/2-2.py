# Completed by Braeden Moore
# 2024-12-01T01:34:30.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

def test(l):
    inc = l[1] > l[0]
    for n in range(len(l) - 1):
        if abs(l[n + 1] - l[n]) > 3 or abs(l[n + 1] - l[n]) == 0:
            return False
        if (l[n + 1] < l[n] and inc) or (not inc and l[n + 1] > l[n]):
            return False
    print(l)
    return True

for i in input:
    l = list(map(int, i.split(" ")))
    if test(l):
        ans += 1
    else:
        for j in range(len(l)):
            if test(l[:j] + l[j + 1:]):
                ans += 1
                break

submit(DAY, PART, ans)
