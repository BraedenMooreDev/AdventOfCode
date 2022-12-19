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
PART = 2

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

inputContent = s

# =================================================================== #

minX = 0
maxX = 0
minY = 0
maxY = 0

minC = 0
maxC = 4_000_000

if len(inputContent.split("\n")) == 14:
    maxC = 20

sensors = {}
beacons = []

grid = {}

def printGrid():

    print()
    for yI in range(minC, maxC + 1):

        if len(str(yI)) == 1:
            print(f"  {yI} ", end = "")
        elif len(str(yI)) == 2:
            print(f" {yI} ", end = "")
        else:
            print(f"{yI} ", end = "")

        for xI in range(minC, maxC + 1):
            if (xI,yI) in grid.keys():
                print(grid[(xI,yI)], end = "")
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

    if ans != 0:
        break

    sensor = data[0]
    dist = data[1]

    print(f"{index + 1}/{len(sensors.items())}\n|    {sensor}, {dist}")

    for i in range(-dist - 1, dist + 2):
        
        if ans != 0:
            break

        aX = sensor[0] + i

        if aX < minC or aX > maxC:
            continue

        yOff = dist - abs(i)

        for j in range(0, 1):

            aY = sensor[1] + yOff * (j * 2 - 1)

            if aY < minC or aY > maxC:
                continue

            if (aX, aY) not in grid.keys():
                grid[(aX, aY)] = "#"

            for oIndex, oData in enumerate(sensors.items()):

                oX = oData[0][0]
                oY = oData[0][1]
                oDist = oData[1]

                aDist = abs(aX - oX) + abs(aY - oY)

                if aDist < oDist and (aX, aY) in grid.keys():
                    del grid[(aX, aY)]

if len(inputContent.split("\n")) == 14:
    printGrid()

for coord, val in grid.items():
    if val == "#":
        print(coord)
        ans = coord[0] * 4_000_000 + coord[1]

# =================================================================== #

submit(DAY, PART, ans)

# 15491635598271 (TOO HIGH)