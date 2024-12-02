# Completed by Braeden Moore
# 2024-12-01T00:06:47.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)

left = []
right = {}
for i in input:
    l, r = i.split("   ")
    left += [int(l)]
    if (int(r) in right):
        right[int(r)] += 1 
    else:
        right[int(r)] = 1

left.sort()

ans = 0

for i in left:
    if i in right:
        ans += i * right[i]


submit(DAY, PART, ans)