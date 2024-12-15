# Completed by Braeden Moore
# 2024-12-09T02:53:41.088887
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = ''.join(get_input(DAY))
input = "2333133121414131402"
ans = 0

disk = []
first = 0
last = 0

for i, l in enumerate(input):
    if i % 2 == 0:
        disk += [int(i / 2)] * int(l)
        last = len(disk) - 1
    else:
        disk += ['.'] * int(l)
        
while last >= 0:
    print(disk)
    if disk[last] != ".":
        
        fileLength = 1
            
        for i in range(1, 10):
            if disk[last - i] == disk[last]:
                fileLength += 1
            else:
                break
        
        # print("\t", disk[last - fileLength + 1 : last + 1], fileLength)
        if first < len(disk) and disk[first] == ".":
                        
            spaceLength = 1
            
            for i in range(1, 10):
                if disk[first + i] == ".":
                    spaceLength += 1
                else:
                    break
                            
            if fileLength <= spaceLength:
                for i in range(fileLength):
                    disk[first + i] = disk[last]
                    disk[last] = "."
                    last -= 1
                first = 0
            else:
                first += spaceLength
                
            if first >= len(disk) - 2:
                last -= fileLength
                first = 0
                
        else:
            if first >= last:
                last -= fileLength
                first = 0
            else:
                first += 1
    else:
        last -= 1

    
print(disk)
    
for i, f in enumerate(disk):
    if f != ".":
        ans += i * f
        
submit(DAY, PART, ans)