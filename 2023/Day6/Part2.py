from aoclib import *
import math
DAY = 6
PART = 2

ans = 1

time =  49787980
dist = 298118510661181

for i in range(1,time):
    if (time - i) * i > dist:
        low = i
        break

high = time - low
ans = high - low + 1

submit(DAY, PART, ans)
