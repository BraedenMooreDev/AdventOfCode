# Completed by Braeden Moore
# 2024-12-02T01:07:07.000000
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from _.aoclib import *
DAY_STRING = os.path.basename(__file__)
DAY = int(re.search("\d+", DAY_STRING).group())
PART = 2

input = "".join(get_input(DAY))
ans = 0

m = re.finditer("mul\(\d{1,3},\d{1,3}\)", input)

for n in m:
    before = input[:n.start()][::-1]

    do = re.search("\)\(od", before)
    dont = re.search("\)\(t'nod", before)
    
    if not (do == None and dont == None) and ((do == None and dont != None) or do.start() > dont.start()):
        continue

    p = re.search("mul\(\d{1,3},\d{1,3}\)", n.group()).group()
    a = re.search("\(\d{1,3}", p)
    b = re.search("\d{1,3}\)$", p)
    a = int(a.group()[1:])
    b = int(b.group()[:-1])
    ans += a * b

submit(DAY, PART, ans)