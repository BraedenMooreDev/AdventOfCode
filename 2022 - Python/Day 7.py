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

DAY = 7
PART = 2
s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily input is stored in s

e = """$ cd /
$ ls
dir a
14848514 b.txt
8504156 c.dat
dir d
$ cd a
$ ls
dir e
29116 f
2557 g
62596 h.lst
$ cd e
$ ls
584 i
$ cd ..
$ cd ..
$ cd d
$ ls
4060174 j
8033020 d.log
5626152 d.ext
7214296 k""".strip()

sumTotalSizes = 0
bestSpace = 0

class dir:
    
    def __init__(self, name, superDir):
        self.name = name
        self.superDir = superDir
        self.subDir = {}
        self.files = {}
        self.size = 0

    def addDir(self, name):
        self.subDir[name] = dir(name, self)

    def addFile(self, name, size):
        self.files[name] = size

    def getSize(self):
        global sumTotalSizes

        size = 0

        for f in self.files.values():
            size += f

        for d in self.subDir.values():

            thisSize = d.getSize()
    
            if (thisSize <= 100_000):
                sumTotalSizes += thisSize
            
            size += thisSize

        self.size = size
        return size

    def locateSmallest(self, space):
        global bestSpace

        for d in self.subDir.values():

            if d.size >= space:
                if bestSpace == 0 or d.size < bestSpace:
                    bestSpace = d.size

            d.locateSmallest(space)
        
rootDir = dir('/', None)
currDir = rootDir
        
for line in s.split("\n"):

    cmd = line.split(" ")

    if cmd[0] == "$":

        if cmd[1] == "cd":

            if cmd[2] == "/":
                currDir = rootDir
            elif cmd[2] == "..":
                currDir = currDir.superDir
            else:
                currDir = currDir.subDir[cmd[2]]

    else:

        if cmd[0] == "dir":
            currDir.addDir(cmd[1])
        else:
            currDir.addFile(cmd[1], int(cmd[0]))

neededSpace = rootDir.getSize() - 40_000_000

print(neededSpace)
rootDir.locateSmallest(neededSpace)

ans = bestSpace


submit(DAY, PART, ans)

#5267342

