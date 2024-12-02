# Completed by Braeden Moore
# 2024-12-01T00:03:19.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)

left = []
right = []
for i in input:
    l, r = i.split("   ")
    left += [int(l)]
    right += [int(r)]

left.sort()
right.sort()

ans = 0

for i in range(len(left)):
        ans += abs(left[i] - right[i])

submit(DAY, PART, ans)