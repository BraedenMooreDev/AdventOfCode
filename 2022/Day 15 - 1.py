import requests
import math
import re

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

DAY = 15
PART = 1

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

inputContent = e

# =================================================================== #

minX = 0
maxX = 0
minY = 0
maxY = 0

sensors = {}
beacons = []

y = 2_000_000

if len(inputContent.split("\n")) == 14:
    y = 10

grid = {}

def printGrid(min, max):

    print()
    for y in range(min, max + 1):

        if len(str(y)) == 1:
            print(f"  {y} ", end = "")
        elif len(str(y)) == 2:
            print(f" {y} ", end = "")
        else:
            print(f"{y} ", end = "")

        for x in range(min, max + 1):
            if (x,y) in grid.keys():
                print(grid[(x,y)], end = "")
            else:
                print(".", end = "")
        print()
    print()

for i, line in enumerate(inputContent.split("\n")):

    nums = re.findall("[-]*\d+", line)
    xS = int(nums[0])
    yS = int(nums[1])
    xB = int(nums[2])
    yB = int(nums[3])

    dist = abs(xB - xS) + abs(yB - yS) + 1
    
    sensors[(xS,yS)] = dist
    beacons.append((xB,yB))
    grid[(xS,yS)] = "S"
    grid[(xB, yB)] = "B"

    if xS + dist > maxX:
        maxX = xS + dist
    elif xS - dist < minX:
        minX = xS - dist
    
    if yS + dist > maxY:
        maxY = yS + dist
    elif yS - dist < minY:
        minY = yS - dist

    if xB > maxX:
        maxX = xB
    elif xB < minX:
        minX = xB
    
    if yB > maxY:
        maxY = yB
    elif yB < minY:
        minY = yB

for index, data in enumerate(sensors.items()):

    sensor = data[0]
    dist = data[1]

    print(f"{index + 1}/{len(sensors.items())}\n|    {sensor}, {dist}")

    if y >= sensor[1] - dist and y <= sensor[1] + dist:
        for x in range(sensor[0] - dist, sensor[0] + dist):
            d = abs(x - sensor[0]) + abs(y - sensor[1])
            if d < dist and (x, y) not in grid:
                grid[(x,y)] = "#"

printGrid(0, 30)

for x in range(minX, maxX + 1):
    if (x,y) not in grid and x >= 0 and x <= 0:
        print(x, y)
    if (x,y) in grid and grid[(x,y)] == "#":
        ans += 1

# =================================================================== #

submit(DAY, PART, ans)