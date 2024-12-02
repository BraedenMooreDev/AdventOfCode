from aoclib import *
DAY = 3
PART = 2

#88161816
#88162400

pInp = get_input(DAY)

a = []

for row in pInp:
    col = []
    for cha in row:
        col.append(cha)
    a.append(col)

ans = 0

def numScan(y, x):

    if not str.isdigit(a[y][x]):
        return 0
    
    r = a[y]
    offset = 1
    buff = r[x]
    while offset <= x and str.isdigit(r[x - offset]):
        buff = r[x - offset] + buff
        a[y][x - offset] = "-"
        offset += 1

    offset = 1

    while (x + offset) < len(r) and str.isdigit(r[x + offset]):
        buff = buff + r[x + offset]
        a[y][x + offset] = "-"
        offset += 1


    #print("Replacing", buff)
    #print("Now", a[y])

    return int(buff)

def circleScan(x, y):

    val = 0
    count = 0
    prod = 1

    if x > 0 and y > 0:
        val = numScan(y-1, x-1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0
    if y > 0:
        val = numScan(y-1, x)
        if val >= 1:
            count += 1
            prod *= val
            val = 0
    if x < len(a[y]) - 1 and y > 0:
        val = numScan(y-1, x+1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0

    if x > 0:
        val = numScan(y, x-1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0
    if x < len(a[y]) - 1:
        val = numScan(y, x+1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0

    if x > 0 and y < len(a) - 1:
        val = numScan(y+1, x-1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0
    if y < len(a) - 1:
        val = numScan(y+1, x)
        if val >= 1:
            count += 1
            prod *= val
            val = 0
    if x < len(a[y]) - 1 and y < len(a) - 1:
        val = numScan(y+1, x+1)
        if val >= 1:
            count += 1
            prod *= val
            val = 0

    if count == 2:
        print(prod)
        return prod
    else:
        return 0

for u in range(len(a)):
    for v in range(len(a[u])):
        if a[u][v] == "*":
            ans += circleScan(v, u)

submit(DAY, PART, ans)
