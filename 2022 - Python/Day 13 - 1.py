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

DAY = 13
PART = 1

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e


inputContent = s

# =================================================================== #

leftList = []
rightList = []
orderList = []

def isList(val):
    return isinstance(val, list)

def compare(left, right, leadSpaces, toPrint):

    leftPos = 0
    rightPos = 0

    while leftPos < len(left) and rightPos < len(right):

        l = left[leftPos]
        leftPos += 1
        r = right[rightPos]
        rightPos += 1

        if toPrint: print(f"{leadSpaces}- Compare {l} vs {r}")

        if not isList(l) and not isList(r):

            if int(l) < int(r):
                if toPrint: print(f"{leadSpaces}  - Left side is smaller, so inputs are in the right order")
                return True
            elif int(l) > int(r):
                if toPrint: print(f"{leadSpaces}  - Right side is smaller, so inputs are not in the right order")
                return False

        elif isList(l) and isList(r):

            result = compare(l, r, leadSpaces + "  ", toPrint)

            if result != None:
                return result

        elif isList(l) and not isList(r):

            if toPrint: print(f"{leadSpaces}  - Mixed types; convert right to [{r}] and retry comparison")
            leftPos -= 1
            rightPos -= 1
            leadSpaces += "  "
            r = right[rightPos] = [r]

        elif not isList(l) and isList(r):
            
            if toPrint: print(f"{leadSpaces}  - Mixed types; convert left to [{l}] and retry comparison")
            leftPos -= 1
            rightPos -= 1
            leadSpaces += "  "
            l = left[leftPos] = [l]

    if leftPos < len(left) and rightPos >= len(right):
        if toPrint: print(f"{leadSpaces}- Right side ran out of items, so inputs are not in the right order")
        return False
    elif leftPos >= len(left) and rightPos < len(right):
        if toPrint: print(f"{leadSpaces}- Left side ran out of items, so inputs are in the right order")
        return True

left = None
right = None
orderCount = 0
toPrint = True

for i, line in enumerate(inputContent.split("\n")):
    
    if i % 3 == 0:
        left = eval(line)
    elif i % 3 == 1:
        right = eval(line)

        if toPrint: print(f"== Pair {int((i + 2) / 3)} ==")
        if toPrint: print(f"- Compare {left} vs {right}")

        order = compare(left, right, "  ", toPrint)

        leftList.append(left)
        rightList.append(right)
        orderList.append(order)

        if order:
            orderCount += int((i + 2) / 3)

        if toPrint: print()

ans = orderCount

# =================================================================== #

submit(DAY, PART, ans)
# 4558 (TOO LOW)
# 5226 (TOO LOW)
# 5486 (UNKNOWN)
# 5350 (CORRECT)