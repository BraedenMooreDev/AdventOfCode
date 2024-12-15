# Completed by Braeden Moore
# 2024-12-07T00:29:51.236535
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = get_input(DAY)
ans = 0

def generateOpSets(n):
    opSets = []
    for i in range(pow(2, n - 1)):
        opSets += [format(i, '0' + str(n - 1) + 'b')]
    return opSets

for l in input:
    testVal, ops = list(l.split(":"))
    firstVal = int(ops.split(" ")[1])
    ops = ops.split(" ")[2:]
    opSets = generateOpSets(len(ops) + 1)
    for opSet in opSets:
        val = firstVal
        for i, op in enumerate(ops):
            if opSet[i] == '0':
                val += int(op)
            elif opSet[i] == '1':
                val *= int(op)
        #print(opSet, ops, val)
        if val == int(testVal):
            ans += val
            break
    
submit(DAY, PART, ans)