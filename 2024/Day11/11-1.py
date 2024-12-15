# Completed by Braeden Moore
# 2024-12-11T22:28:35.728160
import os, sys, re, copy
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = ''.join(get_input(DAY))
# input = "125 17"
ans = 0

headStone = None
currStone = None

class Stone:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None
    
    def cut(self):
        global headStone, ans
        mid = len(str(self.val)) // 2
        left = int(str(self.val)[:mid])
        right = int(str(self.val)[mid:])
        self.val = right
        newStone = Stone(left)
        newStone.prev = self.prev
        newStone.next = self
        if newStone.prev is None:
            headStone = newStone
        else:
            self.prev.next = newStone
        self.prev = newStone
        ans += 1

    def setOne(self):
        self.val = 1

    def expand(self):
        self.val *= 2024
    
    def isZero(self):
        return self.val == 0
    
    def isEven(self):
        return len(str(self.val)) % 2 == 0
        
    def printAll(self):
        print(self.val, end=" ")
        if not self.next is None:
            self.next.printAll()
        else:
            print()

for val in map(int, input.split(" ")):
    print(val)
    stone = Stone(val)
    ans += 1
    
    if headStone is None:
        headStone = stone
    elif not currStone is None:
        currStone.next = stone
        stone.prev = currStone
    
    currStone = stone

for blink in range(75):
    currStone = headStone
    while not currStone is None:
        if currStone.isZero():
            currStone.setOne()
        elif currStone.isEven():
            currStone.cut()
        else:
            currStone.expand()
        currStone = currStone.next
    print(blink + 1, " blinks:", ans)
    # headStone.printAll()
    
submit(DAY, PART, ans)