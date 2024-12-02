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

DAY = 4
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

overlapCount = 0

for line in s.split("\n"):

    a = int(line.split(",")[0].split("-")[0])
    b = int(line.split(",")[0].split("-")[1])
    c = int(line.split(",")[1].split("-")[0])
    d = int(line.split(",")[1].split("-")[1])

## Part 1
##    if((a <= c and b >= d) or (c <= a and d >= b)):
##        overlapCount += 1


## Part 2
    first = []

    for i in range(a,b + 1):
        first.append(i)


    for j in range(c,d + 1):
        if(j in first):
            overlapCount += 1
            break

print(overlapCount)
ans = overlapCount

submit(DAY, PART, ans)

#462
