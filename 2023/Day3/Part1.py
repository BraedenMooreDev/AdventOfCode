from aoclib import *
DAY = 3
PART = 1

a = get_input(DAY)
ans = 0

buf = ""
valid = True

def check(x, y):
    if (x > 0 and y > 0 and y < len(a) and x < len(a[y])):
        if str.isdigit(a[y][x]) or a[y][x] == ".":
            return False
        else:
            return True
    else:
        return False

for y in range(0, len(a)):
    for x in range(0, len(a[y])):
        c = a[y][x]
        if str.isdigit(c):
            buf += c
            if check(x - 1, y - 1):
                valid = False
            if check(x, y - 1):
                valid = False
            if check(x + 1, y - 1):
                valid = False
            if check(x + 1, y):
                valid = False
            if check(x + 1, y + 1):
                valid = False
            if check(x, y + 1):
                valid = False
            if check(x - 1, y + 1):
                valid = False
            if check(x - 1, y):
                valid = False
        else:
            if len(buf) > 0:
                if not valid:
                    ans += int(buf)
                buf = ""
                valid = True

    if len(buf) > 0:
        if not valid:
            ans += int(buf)
        buf = ""
        valid = True

submit(DAY, PART, ans)
