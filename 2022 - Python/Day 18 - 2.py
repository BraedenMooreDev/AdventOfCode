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

DAY = 18
PART = 2

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

inputContent = s

# =================================================================== #

grid = {}
faces = 0

class cube:

    def __init__(self, coords):
        global grid, faces

        self.x = int(coords[0])
        self.y = int(coords[1])
        self.z = int(coords[2])

        self.east = False
        self.west = False
        self.up = False
        self.down = False
        self.north = False
        self.south = False

        grid[(self.x, self.y, self.z)] = self

        d = 10

        for i in [1, d]: 
            if not self.checkFace(+i, 0, 0): break
        for i in [1, d]: 
            if not self.checkFace(-i, 0, 0): break
        for i in [1, d]: 
            if not self.checkFace(0, +i, 0): break
        for i in [1, d]: 
            if not self.checkFace(0, -i, 0): break
        for i in [1, d]: 
            if not self.checkFace(0, 0, +i): break
        for i in [1, d]: 
            if not self.checkFace(0, 0, -i): break

    def checkFace(self, xOff, yOff, zOff):
        global grid, faces

        coord = (self.x + xOff, self.y + yOff, self.z + zOff)
        face = True
        if coord in grid.keys():
            face = False

        if yOff == 0 and zOff == 0:
            if xOff > 0:
                if not self.east and face: faces += 1
                if self.east and not face: faces -= 1
                self.east = face
                if not face: 
                    if grid[coord].west: faces -= 1
                    grid[coord].west = False
            elif xOff < 0:
                if not self.west and face: faces += 1
                if self.west and not face: faces -= 1
                self.west = face
                if not face: 
                    if grid[coord].east: faces -= 1
                    grid[coord].east = False
        elif xOff == 0 and zOff == 0:
            if yOff > 0:
                if not self.up and face: faces += 1
                if self.up and not face: faces -= 1
                self.up = face
                if not face: 
                    if grid[coord].down: faces -= 1
                    grid[coord].down = False
            elif yOff < 0:
                if not self.down and face: faces += 1
                if self.down and not face: faces -= 1
                self.down = face
                if not face: 
                    if grid[coord].up: faces -= 1
                    grid[coord].up = False
        elif xOff == 0 and yOff == 0:
            if zOff > 0:
                if not self.north and face: faces += 1
                if self.north and not face: faces -= 1
                self.north = face
                if not face: 
                    if grid[coord].south: faces -= 1
                    grid[coord].south = False
            if zOff < 0:
                if not self.south and face: faces += 1
                if self.south and not face: faces -= 1
                self.south = face
                if not face: 
                    if grid[coord].north: faces -= 1
                    grid[coord].north = False

        return face

for i, line in enumerate(inputContent.split("\n")):
    cube(line.split(","))

ans = faces

# =================================================================== #

submit(DAY, PART, ans)
# 3660 (TOO HIGH)
# 7056 
# 8271
# 2834 (TOO HIGH)
# 2554 (TOO HIGH)