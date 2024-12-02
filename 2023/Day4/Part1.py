from aoclib import *
DAY = 4
PART = 2

a = get_input(DAY)
ans = 0

cards = []

for i in range(len(a)):
    cards.append([0, 1])

for line in a:
    card = line.split(":")
    sets = card[1].split("|")

    target = sets[0][1:].split(" ")
    you = sets[1][1:].split(" ")

    pnt = 0
##    print(card)
    for num in you:
        if len(num) > 0:
            if num in target:
##                print(num, pnt)
                if pnt == 0:
                    pnt = 1
                else:
                    pnt += 1

    cardId = int(card[0].split(" ")[-1])
    cards[cardId - 1][0] = pnt

    if pnt > 0:
        for i in range(pnt):
            if cardId + i < len(a):
               # print(cardId + i, card, pnt)
                cards[cardId + i][1] += cards[cardId - 1][1]

print(cards)

for c in cards:
    ans += c[1]
    
submit(DAY, PART, ans)
