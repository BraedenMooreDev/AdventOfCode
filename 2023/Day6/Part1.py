from aoclib import *
DAY = 6
PART = 1

a = get_example(DAY)
#a = get_input(DAY)
ans = 1

##time = [7,15,30]
##dist = [9,40,200]

time = [49787980]
dist = [298118510661181]

for r in range(len(time)):
    count = 0
    for t in range(1, time[r] - 1):
        if (time[r] - t) * t > dist[r]:
            count += 1
        
    ans *= count

submit(DAY, PART, ans)
