from aoclib import *
DAY = 2
PART = 2

pInp = get_input(DAY)

ans = 0

R = 12
G = 13
B = 14

for game in pInp:
    gameId = int(game.split(":")[0][5:])
    subs = game.split(":")[1].split(";")
    pos = True

    minR = 0
    minG = 0
    minB = 0
    
    for sub in subs:
        r = 0
        g = 0
        b = 0

        grabs = sub.split(",")
        for grab in grabs:
            num = int(grab.split(" ")[1])
            color = grab.split(" ")[2]

            if color == 'red':
                r += num
            if color == 'green':
                g += num
            if color == 'blue':
                b += num

        if r > minR:
            minR = r
        if g > minG:
            minG = g
        if b > minB:
            minB = b

    if pos:
        ans += minR * minG * minB

submit(DAY, PART, ans)
