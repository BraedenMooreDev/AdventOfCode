# Completed by Braeden Moore
# 2024-12-09T00:39:27.035698
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = ''.join(get_input(DAY))
# input = "2333133121414131402"
ans = 0

disk = []
first = 0
last = 0

for i, l in enumerate(input):
    if i % 2 == 0:
        disk += [int(i / 2)] * int(l)
        last = len(disk) - 1
    else:
        if first == 0:
            first = len(disk) - 1
        disk += ['.'] * int(l)
        
        
while first <= last:
    if disk[first] == ".":
        if disk[last] != ".":
            disk[first] = disk[last]
            disk.pop(last)
            last -= 1
            first += 1
            # print(disk)
        else:
            last -= 1
    else:
        first += 1

for i, f in enumerate(disk):
    if f != ".":
        ans += i * f
    
# print(disk)
        
submit(DAY, PART, ans)