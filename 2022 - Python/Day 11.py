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

DAY = 11
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

# =================================================================== #

inputContent = s

# =================================================================== #
# =================================================================== #

ans = 0

monkeys = []
commonDivisor = 1

class monkey():

    def __init__(self, items, op, test, yes, no):
        self.index = index
        self.items = items
        self.op = op
        self.test = test
        self.yes = yes
        self.no = no
        self.inspectCount = 0

    def inspect(self, commonDivisor):

        while len(self.items) > 0:

            self.inspectCount += 1
            item = int(self.items.pop(0))

            newVal = int(eval(self.op.replace("old", str(item))))

            newVal = int(newVal % commonDivisor)

            if newVal % self.test == 0:
                monkeys[self.yes].items.append(newVal)
            else:
                monkeys[self.no].items.append(newVal)            
            
items = []
op = ""
test = 0
yes = 0
no = 0    

for index, line in enumerate(inputContent.split("\n")):
    
    i = index % 7

    if i == 0:
        items = []
        op = ""
        test = 0
        yes = 0
        no = 0
    elif i == 1:
        items = line.strip().replace("Starting items: ", "").split(", ")
    elif i == 2:
        op = line.strip().split("=")[1].strip()
    elif i == 3:
        test = int(line.strip().split(" ")[3])
    elif i == 4:
        yes = int(line.strip().split(" ")[5])
    elif i == 5:
        no = int(line.strip().split(" ")[5])
        monkeys.append(monkey(items, op, test, yes, no))

for m in monkeys:
    commonDivisor *= m.test

print(commonDivisor)

for i in range(1, 10001):

    for m in monkeys:
        m.inspect(commonDivisor)

    if i == 1 or i == 20 or i % 1000 == 0:
        print(f"== After round {i} ==")
        for j, m in enumerate(monkeys):
            print(f"Monkey {j} inspected items {m.inspectCount} times.")

bestA = -1
bestB = -1

print("== After round 10000 ==")
for i, m in enumerate(monkeys):
    print(f"Monkey {i} inspected items {m.inspectCount} times.")

    if m.inspectCount > bestA:
        bestB = bestA
        bestA = m.inspectCount
    elif m.inspectCount > bestB:
        bestB = m.inspectCount

ans = bestA * bestB

# =================================================================== #
# =================================================================== #

submit(DAY, PART, ans)