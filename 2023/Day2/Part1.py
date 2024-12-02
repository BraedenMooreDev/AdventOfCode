from aoclib import *
DAY = 2
PART = 1

pInp = get_input(DAY)

ans = 0

R = 12
G = 13
B = 14

for game in pInp:
    gameId = int(game.split(":")[0][5:])
    subs = game.split(":")[1].split(";")
    pos = True
    
    for sub in subs:
        r = R
        g = G
        b = B

        grabs = sub.split(",")
        for grab in grabs:
            num = int(grab.split(" ")[1])
            color = grab.split(" ")[2]

            if color == 'red':
                r -= num
            if color == 'green':
                g -= num
            if color == 'blue':
                b -= num

        if r < 0 or g < 0 or b < 0:
            pos = False
            break

    if pos:
        ans += gameId

submit(DAY, PART, ans)
