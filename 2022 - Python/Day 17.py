import requests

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

DAY = 14
PART = 2

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

e ="""498,4 -> 498,6 -> 496,6
503,4 -> 502,4 -> 502,9 -> 494,9"""

inputContent = s

# =================================================================== #

minX = 500
maxX = 500
minY = 0
maxY = 0

arr = []

def printArr(arr):

    for row in arr:
        for c in row:
            print(c, end = "")
        print()
    print()

def lerp(a, b):

    a[0] = int(a[0])
    a[1] = int(a[1])

    b[0] = int(b[0])
    b[1] = int(b[1])

    if a[0] == b[0]:

        dist = abs(a[1] - b[1]) + 1
        dir = int((a[1] - b[1]) / (dist - 1))

        for i in range(dist):
            #print(a[0] - 400, int(a[1] - dir * i))
            arr[int(a[1] - dir * i)][a[0] - minX] = "#"
    
    elif a[1] == b[1]:

        dist = abs(a[0] - b[0]) + 1
        dir = int((a[0] - b[0]) / (dist - 1))

        for i in range(dist):
            #print(int(a[0] - dir * i) - 400, a[1])
            arr[a[1]][int(a[0] - dir * i) - minX] = "#"

for i, line in enumerate(inputContent.split("\n")):

    points = line.split(" -> ")

    for point in points:
        coord = point.split(",")
        x = int(coord[0])
        y = int(coord[1])

        if x > maxX:
            maxX = x
        elif x < minX:
            minX = x
        
        if y > maxY:
            maxY = y
        elif y < minY:
            minY = y

maxY += 2

minX = 300
maxX = 700

sandX = 500 - minX
sandY = 0

for y in range(minY, maxY + 1):
    row = []
    for x in range(minX, maxX + 1):
        if y == maxY:
            row.append("#")
        else:
            row.append(".")
    arr.append(row)

for i, line in enumerate(inputContent.split("\n")):
    
    points = line.split(" -> ")

    for i in range(len(points) - 1):
        lerp(points[i].split(","), points[i + 1].split(","))

arr[sandY][sandX] = "+"

printArr(arr)

def moveSand(x, y):

    if y + 1 > maxY:
        return False

    if arr[y + 1][x] == ".":
        return moveSand(x, y + 1)
    

    if x - 1 < 0:
        return False

    if arr[y + 1][x - 1] == ".":
        return moveSand(x - 1, y + 1)


    if x + 1 > (maxX - minX):
        return False

    if arr[y + 1][x + 1] == ".":
        return moveSand(x + 1, y + 1)

    arr[y][x] = "o"
    return True

while (moveSand(sandX, sandY) and arr[sandY][sandX] != 'o'):
    ans += 1
    #printArr(arr)
ans += 1

printArr(arr)

# =================================================================== #

submit(DAY, PART, ans)
# 26844 (TOO LOW)