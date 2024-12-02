# Completed by Braeden Moore
# 2024-12-02T00:27:50.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

for i in input:
    l = list(map(int, i.split(" ")))
    safe = True
    inc = l[1] > l[0]
    for n in range(len(l) - 1):
        if abs(l[n + 1] - l[n]) > 3 or abs(l[n + 1] - l[n]) == 0:
            safe = False
        if (l[n + 1] < l[n] and inc) or (not inc and l[n + 1] > l[n]):
            safe = False
    if safe:
        ans += 1

submit(DAY, PART, ans)
