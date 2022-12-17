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

DAY = 8
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

treeMap = []
bestScore = 0
bestTree = None

class tree:

    def __init__(self, val, x, y):
        self.val = val
        self.x = x
        self.y = y

    def getVisible(self):
        global treeMap
        global bestScore
        global bestTree
        
        left = True
        leftDis = 0
        right = True
        rightDis = 0
        up = True
        upDis = 0
        down = True
        downDis = 0

        if self.x == 0 or self.x == len(treeMap[0]) - 1 or self.y == 0 or self.y == len(treeMap) - 1:
            return True

        for i in range(1, x + 1):
            leftDis = i
            if treeMap[y][x - i].val >= self.val:
                left = False
                break
                

        for i in range(1, len(treeMap[0]) - x):
            rightDis = i
            if treeMap[y][x + i].val >= self.val:
                right = False
                break
                

        for i in range(1, y + 1):
            upDis = i
            if treeMap[y - i][x].val >= self.val:
                up = False
                break

        for i in range(1, len(treeMap) - y):
            downDis = i
            if treeMap[y + i][x].val >= self.val:
                down = False
                break

##        print(self.val, x, y, "Distances", upDis, leftDis, downDis, rightDis)

        score = leftDis * rightDis * upDis * downDis

        if score > bestScore:
            bestScore = score
            bestTree = self
        
        return (left or right or up or down)
        

for y, line in enumerate(s.split("\n")):
    row = []
    for x, char in enumerate(line):
        row.append(tree(int(char), x, y))
    treeMap.append(row)

visCount = 0

for y in range(len(treeMap)):
    for x in range(len(treeMap[y])):
        if treeMap[y][x].getVisible():
            visCount += 1

ans = bestScore
        
submit(DAY, PART, ans)
