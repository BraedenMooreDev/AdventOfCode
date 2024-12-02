from aoclib import *
import math
from copy import deepcopy
DAY = 12
PART = 2

a = get_example(DAY, 1)
##a = get_input(DAY)
##a = """.???#??????#. 6,1
##???##???##?#??#?#..# 1,14,1
###??????#????#?###?# 3,1,10,1
##.???????#????. 1,2,1,2
##?##?.??.???.. 3,2,2
###.?###?#??. 1,5
##?#??#??????????.??.? 7,2,3,1
##???###?#.##??? 8,3
##.##???.?????? 2,1,2""".split("\n")
    #4, 2, 2, 13, 4, 1, 12, 1, 16
ans = 0
toPrint = True
tally = 0

def run(cond, condIndex, group, groupIndex):
    global tally
    if toPrint:
        print("\n","".join(cond), ",".join(list(map(lambda x: str(x), group))))
        print(" " * (condIndex),"^", end=" ")
        print(" " * (len(cond) - condIndex - 2 + groupIndex * 2), "^", end="\n  ")

    if condIndex >= len(cond):
        if groupIndex >= len(group):
            if toPrint: print("Ended with success")
            tally += 1
            return 1
        else:
            if toPrint: print("Ended with failure")
            return 0
        
    if cond[condIndex] == ".":
        if toPrint: print("Skip .", end=" ")
        return run(cond, condIndex + 1, group, groupIndex)
    elif cond[condIndex] != ".":
        if groupIndex < len(group) and toPrint: print("Checking", group[groupIndex], end=" ")
        if groupIndex >= len(group) or condIndex + group[groupIndex] - 1 >= len(cond):
            if toPrint: print("Not long enough", end=" ")
            return 0
        result = 0
        if cond[condIndex] == "?":
            tempB = deepcopy(cond)
            tempB[condIndex] = "."
            if toPrint: print("Split .", end=" ")
            result += run(tempB, condIndex + 1, group, groupIndex)
        if "." not in cond[condIndex:condIndex + group[groupIndex]] and (condIndex + group[groupIndex] == len(cond) or cond[condIndex + group[groupIndex]] != "#"):
            tempA = deepcopy(cond)
            tempA[condIndex : condIndex + group[groupIndex]] = "#" * group[groupIndex]
            if condIndex + group[groupIndex] < len(cond): tempA[condIndex + group[groupIndex]] = "."
            if toPrint: print("FIT!", end=" ")
            result += run(tempA, condIndex + group[groupIndex] + 1, group, groupIndex + 1)
        else:
            if toPrint: print("No Fit", end=" ")
            return 0
        return result

for line in a[5:6]:
    arr = 0
    cond = list("?".join([line.split(" ")[0]] * 5))
    group = list(map(lambda x: int(x), line.split(" ")[1].split(","))) * 5
    tally = 0
    result = run(cond, 0, group, 0)
    print(line, " - ", result, tally, " arrangement(s)")
    ans += tally

        
submit(DAY, PART, ans)
