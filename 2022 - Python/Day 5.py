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

DAY = 5
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

readingCrates = True

cratesE = [['Z','N'],
           ['M','C','D'],
           ['P']]

cratesS = [['g','t','r','w'],
           ['g','c','h','p','m','s','v','w'],
           ['c','l','t','s','g','m'],
           ['j','h','d','m','w','r','f'],
           ['p','q','l','h','s','w','f','j'],
           ['p','j','d','n','f','m','s'],
           ['z','b','d','f','g','c','s','j'],
           ['r','t','b'],
           ['h','n','w','l','c']]

moveList = []

for line in s.split("\n"):

    splitLine = line.split(" ")

    if (readingCrates):
    
        if (line == ""):
            readingCrates = False
    else:

        count = int(splitLine[1])
        source = int(splitLine[3]) - 1
        target = int(splitLine[5]) - 1

        moveList.append([count, source, target])
        
##        print(count, source, target)

for move in moveList:
    
    mover = []

    for a in range(move[0]):
        mover.append(cratesS[move[1]].pop())
        
    cratesS[move[2]] += mover[::-1]

ans = ""
for crate in cratesS:
    ans += crate[-1]

submit(DAY, PART, ans)

