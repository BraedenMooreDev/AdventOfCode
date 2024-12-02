from aoclib import *
DAY = 1
PART = 2

pInp = get_input(DAY)

print(pInp)

dic = {"one":1, "two":2, "three":3, "four":4, "five":5, "six":6, "seven":7, "eight":8, "nine":9}

tot = 0


for l in pInp:

    first = -1
    last = -1

    i = 0
    j = 1

    while i < len(l):

        #print(l, first, last, i, j)

        s = l[i:j]

        if str.isdigit(s):
            if first == -1:
                first = int(s)
            last = int(s)

        inDic = False

        for d in dic.keys():
            if s == d[0:len(s)]:
                inDic = True
                break

        if inDic and j <= len(l):
            if s in dic.keys():
                if first == -1:
                    first = dic[s]
                last = dic[s]
                i += 1
            else:
                j += 1
        elif i < j:
            i += 1
                
    #print(l, first, last)
    tot += 10 * first + last
        
        
ans = tot
submit(DAY, PART, ans)
