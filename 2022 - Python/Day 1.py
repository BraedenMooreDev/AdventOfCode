import requests

AOC_COOKIE = '53616c7465645f5f3f772a241bf30a7b022500f4b49fd860556f950f0d1a163ebff8489bdc979cf6a73f3248fce9febd0457e2786032c07a5b2041beb4ca7d20'
YEAR = '2022'

def get_input(day):
    req = requests.get(f'https://adventofcode.com/{YEAR}/day/{day}/input', 
                       headers={'cookie':'session='+AOC_COOKIE})
    return req.text

def get_example(day,offset=0):
    req = requests.get(f'https://adventofcode.com/{YEAR}/day/{day}',
                       headers={'cookie':'session='+AOC_COOKIE})
    return req.text.split('<pre><code>')[offset+1].split('</code></pre>')[0]

DAY = 1
s = get_input(DAY).strip() # the daily input is stored in s

max1 = 0
max2 = 0
max3 = 0
val = 0

for line in s.split("\n"):
    if(len(line) == 0):
        val = 0
    else:
        val += int(line)


    if(val > max1):
        max3 = max2
        max2 = max1
        max1 = val
    elif(val > max2):
        max3 = max2
        max2 = val
    elif(val > max3):
        max3 = val

print(max1 + max2 + max3)
