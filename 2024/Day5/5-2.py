# Completed by Braeden Moore
# 2024-12-05T00:26:34.892710
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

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
incorrectUpdates = []

for update in updates:
    allGood = True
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
    else:
        incorrectUpdates += [update]

newlyCorrectUpdates = []

def reorderUpdate(update, i = 1):
    if i >= len(update):
        print(update)
        return update
    
    curr = update[i]
    prev = update[i - 1]
    if prev in before.keys():
        prevBefore = before[prev]
    
    if curr in prevBefore:
        # Swap
        update[i] = prev
        update[i - 1] = curr
        
        if i > 1:
            return reorderUpdate(update, i - 1)
    
    return reorderUpdate(update, i + 1)
    
for update in incorrectUpdates:
    newlyCorrectUpdates += [reorderUpdate(update)]
    
for update in newlyCorrectUpdates:
    ans += int(update[int(len(update) / 2)])
    
submit(DAY, PART, ans)