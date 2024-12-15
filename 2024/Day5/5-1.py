# Completed by Braeden Moore
# 2024-12-05T00:14:45.017133
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

before = {}
updates = []
    
afterBefore = False
for i in range(len(input)):
    l = input[i]
    if l == "":
        afterBefore = True
        continue
        
    if not afterBefore:
        a, b = list(l.split("|"))
        if b in before.keys():
            before[b] += [a]
        else:
            before[b] = [a]
    else:
        updates += [l.split(",")]

correctUpdates = []

for update in updates:
    allGood = True
    print(update)
    for i in range(len(update)):
        val = update[i]
        if val in before.keys():
            found = True
            for b in update[:i]:
                if not b in before[val]:
                    found = False
                    break
            if not found:
                allGood = False
                break 
    if allGood:
        correctUpdates += [update]

for update in correctUpdates:
    ans += int(update[int(len(update) / 2)])
    
submit(DAY, PART, ans)