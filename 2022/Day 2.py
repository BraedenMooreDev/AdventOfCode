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

DAY = 2
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s

totalScore = 0

for line in s.split("\n"):
    score = 0
    a = line.split(' ')
    if (a[0] == 'A'):

        if (a[1] == 'X'):
            score += 3
        elif (a[1] == 'Y'):
            score += 1 + 3
        elif (a[1] == 'Z'):
            score += 2 + 6

    elif (a[0] == 'B'):

        if (a[1] == 'X'):
            score += 1
        elif (a[1] == 'Y'):
            score += 2 + 3
        elif (a[1] == 'Z'):
            score += 3 + 6

    elif (a[0] == 'C'):

        if (a[1] == 'X'):
            score += 2
        elif (a[1] == 'Y'):
            score += 3 + 3
        elif (a[1] == 'Z'):
            score += 1 + 6

    totalScore += score

print(totalScore)
ans = totalScore

submit(DAY, PART, ans)
