from aoclib import *
DAY = 7
PART = 2

##a = get_example(DAY)
a = get_input(DAY)
ans = 0

hands = {}

def score(rank, hand):
    return rank * pow(15, 5) + cardVal(hand[0]) * pow(15, 4) + cardVal(hand[1]) * pow(15, 3) + cardVal(hand[2]) * pow(15, 2) + cardVal(hand[3]) * pow(15, 1) + cardVal(hand[4])

def cardVal(c):
    if str.isdigit(c):
        return int(c)
    else:
        if c == 'T':
            return 10
        if c == 'J':
            return 1
        if c == 'Q':
            return 12
        if c == 'K':
            return 13
        if c == 'A':
            return 14
        
def rank(hand):
    d = {}
    for i in range(5):
        if hand[i] in d.keys():
            d[hand[i]] += 1
        else:
            d[hand[i]] = 1

    sortedKeys = list(map(lambda x: x[0], sorted(d.items(), key=lambda x: x[1])))[::-1]
    if "J" in d.keys():
        val = d["J"]
        del d["J"]
        sortedKeys = list(map(lambda x: x[0], sorted(d.items(), key=lambda x: x[1])))[::-1]
        if len(d) == 0:
            return score(7, hand)
        d[list(sortedKeys)[0]] += val

##    print(hand, d, sortedKeys)
    if len(d) == 1:
        return score(7, hand)
    if len(d) == 2:
        if d[sortedKeys[0]] == 4:
            return score(6, hand)
        else:
            return score(5, hand)
    if len(d) == 3:
        if d[sortedKeys[0]] == 3:
            return score(4, hand)
        else:
            return score(3, hand)
    if len(d) == 4:
        return score(2, hand)
    if len(d) == 5:
        return score(1, hand)

for line in a:
    hand, bid = line.split(" ")
    hands[(hand, int(bid))] = rank(hand)


rankings = list(map(lambda x: x[0], sorted(hands.items(), key=lambda x: x[1])))

for i in range(len(rankings)):
    ans += (i + 1) * rankings[i][1]
    
submit(DAY, PART, ans)
