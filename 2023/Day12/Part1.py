from aoclib import *
import math
from copy import deepcopy
DAY = 12
PART = 1

#8046

##a = get_example(DAY, 1)
a = get_input(DAY)
##a = """.???#??????#. 6,1
##???##???##?#??#?#..# 1,14,1
###??????#????#?###?# 3,1,10,1
##.???????#????. 1,2,1,2
##?##?.??.???.. 3,2,2
###.?###?#??. 1,5
##?#??#??????????.??.? 7,2,3,1
##???###?#.##??? 8,3
##.##???.?????? 2,1,2""".split("\n")
ans = 0
toPrint = False

def run(cond, condIndex, group, groupIndex, continuous):
    if toPrint: print("".join(cond), condIndex, groupIndex, continuous)

    if condIndex >= len(cond):
        if groupIndex >= len(group) or (groupIndex == len(group) - 1 and continuous == group[groupIndex]):
            if toPrint: print("SUCCESS")
            return 1
        else:
            if toPrint: print("End -")
            return 0

    if cond[condIndex] == "#":
        continuous += 1
        
        if groupIndex >= len(group) or continuous > group[groupIndex]:
            if toPrint: print("End #")
            if toPrint: print("----")
            return 0
        else:
            if toPrint: print("#")
            return run(cond, condIndex + 1, group, groupIndex, continuous)
    elif cond[condIndex] == ".":

        if groupIndex >= len(group) or continuous < group[groupIndex]:
            if continuous > 0:
                if toPrint: print("End .")
                if toPrint: print("----")
                return 0
            else:
                if toPrint: print(".")
                return run(cond, condIndex + 1, group, groupIndex, 0)
        elif continuous == group[groupIndex]:
            if toPrint: print(".")
            return run(cond, condIndex + 1, group, groupIndex + 1, 0)            
        elif continuous > group[groupIndex]:
            if toPrint: print("End .")
            if toPrint: print("----")
            return 0
    else: # Is ?

        if groupIndex >= len(group) or continuous == group[groupIndex]: # Only possible to be .
            if toPrint: print("? -> .")
            tempA = cond
            tempA[condIndex] = "."
            return run(cond, condIndex + 1, group, groupIndex + 1, 0)
        elif continuous < group[groupIndex]:

            if continuous > 0:
                if toPrint: print("? -> #")
                tempB = deepcopy(cond)
                tempB[condIndex] = "#"
                return run(tempB, condIndex + 1, group, groupIndex, continuous + 1)
            else:                
                if toPrint: print("? -> #/.")
                tempA = deepcopy(cond)
                tempA[condIndex] = "."
                tempB = deepcopy(cond)
                tempB[condIndex] = "#"
                return run(tempA, condIndex + 1, group, groupIndex, 0) + run(tempB, condIndex + 1, group, groupIndex, continuous + 1)

for line in a:
    arr = 0
    cond = list(line.split(" ")[0])
    group = list(map(lambda x: int(x), line.split(" ")[1].split(",")))
    result = run(cond, 0, group, 0, 0)
##    print(line, " - ", result, " arrangement(s)")
    ans += result

    #4, 2, 2, 13, 4, 1, 12, 1, 16
        
submit(DAY, PART, ans)
