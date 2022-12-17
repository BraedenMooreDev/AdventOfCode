import requests
from collections import defaultdict

AOC_COOKIE = '53616c7465645f5f640931702e1182cf3eafca3ae8f9ea58691a397e444bcf8cc9a33ec4b430d2b3bee5f51ada8d2c006295e62fef3f63bdba5df2e74bb967ad'
YEAR = '2022'

def get_input(day):
    req = requests.get(f'https://adventofcode.com/{YEAR}/day/{day}/input', 
                       headers={'cookie':'session='+AOC_COOKIE})
    return req.text

def get_example(day,offset=0):
    req = requests.get(f'https://adventofcode.com/{YEAR}/day/{day}',
                       headers={'cookie':'session='+AOC_COOKIE})
    return req.text.split('<pre><code>')[offset+1].split('</code></pre>')[0]

def submit(day, level, answer):
    print(f'You are about to submit the follwing answer:')
    print(f'>>>>>>>>>>>>>>>>> {answer}')
    input('Press enter to continue or Ctrl+C to abort.')
    data = {
      'level': str(level),
      'answer': str(answer)
    }

    response = requests.post(f'https://adventofcode.com/{YEAR}/day/{day}/answer',
                             headers={'cookie':'session='+AOC_COOKIE}, data=data)
    if 'You gave an answer too recently' in response.text:
        # You will get this if you submitted a wrong answer less than 60s ago.
        print('VERDICT : TOO MANY REQUESTS')
    elif 'not the right answer' in response.text:
        if 'too low' in response.text:
            print('VERDICT : WRONG (TOO LOW)')
        elif 'too high' in response.text:
            print('VERDICT : WRONG (TOO HIGH)')
        else:
            print('VERDICT : WRONG (UNKNOWN)')
    elif 'seem to be solving the right level.' in response.text:
        # You will get this if you submit on a level you already solved.
        # Usually happens when you forget to switch from `PART = 1` to `PART = 2`
        print('VERDICT : ALREADY SOLVED')
    else:
        print('VERDICT : OK !')

ans = 0

# =================================================================== #

DAY = 12
PART = 2

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

e = """Sabqponm
abcryxxl
accszExk
acctuvwj
abdefghi"""

inputContent = s

# =================================================================== #

start = ()
target = ()

grid = []
moves = []
dist = []

for i, line in enumerate(inputContent.split("\n")):
    row = []
    moveRow = []
    distRow = []
    for j, c in enumerate(line):
        if c == "S":
            start = (j, i)
            row.append('`')
        elif c == "E":
            target = (j, i)
            row.append('{')
        else:
            row.append(c)
        moveRow.append("")
        distRow.append(-1)
    grid.append(row)
    moves.append(moveRow)
    dist.append(distRow)

def checkPath(xa, ya, xb, yb):

    if xb >= 0 and yb >= 0 and xb < len(grid[0]) and yb < len(grid):
        if grid[ya][xa] == "`":
            return True

        return (ord(grid[yb][xb]) - ord(grid[ya][xa]) <= 1)
    return False


def inspect(x, y, depth):

    if(dist[y][x] != -1 and dist[y][x] <= depth):
        return

    print("(", x, y, ")", depth)

    dist[y][x] = depth
    moves[y][x] = ""

    if(grid[y][x] == "{"):
        return

    if(checkPath(x, y, x, y - 1)):
        moves[y][x] += "u"
        inspect(x, y - 1, depth + 1)
    else:
        moves[y][x] += " "

    if(checkPath(x, y, x + 1, y)):
        moves[y][x] += "r"
        inspect(x + 1, y, depth + 1)
    else:
        moves[y][x] += " "

    if(checkPath(x, y, x, y + 1)):
        moves[y][x] += "d"
        inspect(x, y + 1, depth + 1)
    else:
        moves[y][x] += " "

    if(checkPath(x, y, x - 1, y)):
        moves[y][x] += "l"   
        inspect(x - 1, y, depth + 1)
    else:
        moves[y][x] += " "

inspect(start[0], start[1], 0)

for row in moves:
    for m in row:
        print(m, end=" ")
    print()

for row in dist:
    for d in row:
        print(d, end=" ")
    print()

ans = dist[target[1]][target[0]]

# =================================================================== #

submit(DAY, PART, ans)