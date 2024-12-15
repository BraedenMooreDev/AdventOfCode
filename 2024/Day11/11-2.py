# Completed by Braeden Moore
# 2024-12-11T23:48:36.921523
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = ''.join(get_input(DAY))
ans = 0

mem = {}

def observe(val):
    if val == 0:
        return [1]
    elif len(str(val)) % 2 == 0:
        v = str(val)
        l = len(v) // 2
        return [int(v[:l]), int(v[l:])]
    else:
        return [val * 2024]

def observeCount(val, blink):
    if blink == 0:
        return 1
    if val in mem.keys() and blink in mem[val].keys():
        return mem[val][blink]
    
    totalCount = 0
    for s in observe(val):
        totalCount += observeCount(s, blink - 1)
    
    if not val in mem.keys():
        mem[val] = {}
        
    mem[val][blink] = totalCount
    
    return totalCount
    
for val in map(int, input.split(" ")):
    ans += observeCount(val, 75)
    
submit(DAY, PART, ans)