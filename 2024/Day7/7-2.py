# Completed by Braeden Moore
# 2024-12-07T00:40:01.290189
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = get_input(DAY)
ans = 0

def int_to_ternary(n):
  """Converts an integer to its ternary representation."""

  if n == 0:
    return "0"

  ternary = ""
  while n > 0:
    n, remainder = divmod(n, 3)
    ternary = str(remainder) + ternary

  return ternary

def generateOpSets(n):
    opSets = []
    for i in range(pow(3, n - 1)):
        opSets += [str(int_to_ternary(i)).zfill(n - 1)]
    return opSets

for index, l in enumerate(input):
    print("Testing ", index, ": ", l)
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
            elif opSet[i] == '2':
                val = int(str(val) + op)
        #print(opSet, ops, val)
        if val == int(testVal):
            ans += val
            break
    
submit(DAY, PART, ans)