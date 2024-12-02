from aoclib import *
DAY = 9
PART = 1

#1974232248

##a = get_example(DAY, 0)
a = get_input(DAY)
ans = 0

lineSeq = []

for line in a:
    seq = [list(map(lambda x: int(x), line.split(" ")))]
    allZero = False
    level = 0;

    while not allZero:
        allZero = True
        nextRow = []
        for i in range(len(seq[level]) - 1):
            diff = seq[level][i + 1] - seq[level][i]
            nextRow.append(diff)
            allZero = allZero and (diff == 0)
            
        seq.append(nextRow)
        level += 1
    
    lineSeq.append(seq)

##    print(seq)
##    print()

for line in lineSeq:

    for i in range(1, len(line)):
        line[-i - 1].insert(0, line[-i - 1][0] - line[-i][0])

    #print(line[0])
    ans += line[0][0]

submit(DAY, PART, ans)
