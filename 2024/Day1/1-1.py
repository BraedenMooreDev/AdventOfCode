# Completed by Braeden Moore
# 2024-12-01T23:14:25.714772
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from aoclib import *
DAY = 1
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