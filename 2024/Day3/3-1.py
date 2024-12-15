# Completed by Braeden Moore
# 2024-12-02T00:12:53.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 1

input = "".join(get_input(DAY))
ans = 0

m = re.findall("mul\(\d{1,3},\d{1,3}\)", input)

for n in m:
    a = re.search("\(\d{1,3}", n)
    b = re.search("\d{1,3}\)$", n)
    a = int(a.group()[1:])
    b = int(b.group()[:-1])
    ans += a * b

submit(DAY, PART, ans)