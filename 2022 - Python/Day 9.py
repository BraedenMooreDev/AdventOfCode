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

DAY = 9
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

e = """R 4
U 4
L 3
D 1
R 4
D 1
L 5
R 2"""

f = """R 5
U 8
L 8
D 3
R 17
D 10
L 25
U 20"""

# =================================================================== #

inputContent = s

# =================================================================== #
# =================================================================== #

ans = 0

positions = {}

x = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
y = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

def updateTail(val):

    aX = x[val - 1]
    aY = y[val - 1]
    bX = x[val]
    bY = y[val]

    dX = abs(aX - bX)
    dY = abs(aY - bY)

    if (dX > 1 and dY >= 1) or (dX >= 1 and dY > 1):
            
        bX += int((aX - bX) / dX)
        bY += int((aY - bY) / dY)

    elif dX > 1:

        bX += int((aX - bX) / dX)

    elif dY > 1:
            
        bY += int((aY - bY) / dY)

    if val == 9:
        positions[str(bX) + "," + str(bY)] = True

    x[val] = bX
    y[val] = bY


for line in inputContent.split("\n"):
    
    move = line.split(" ")
    dir = move[0]
    dis = int(move[1])

    for i in range(dis):
        
        if dir == "R":
            x[0] += 1
        elif dir == "L":
            x[0] -= 1
        elif dir == "U":
            y[0] += 1
        elif dir == "D":
            y[0] -= 1

        for j in range(9):
            updateTail(j + 1)

        #print(f"{dir}, {i+1}/{dis}")
        #print(x)
        #print(y)

ans = len(positions)

# =================================================================== #
# =================================================================== #

submit(DAY, PART, ans)
#3622