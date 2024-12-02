from aoclib import *
DAY = 1
PART = 1

pInp = get_input(DAY)

print(pInp)

tot = 0


for l in pInp:

    first = -1
    last = -1
    for c in l:

        if str.isdigit(c):
            if first == -1:
                first = int(c)
            last = int(c)

    if first != -1 and last != -1:
        tot += 10 * first + last
        
ans = tot
submit(DAY, PART, ans)
