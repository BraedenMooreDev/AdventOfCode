import sys
import requests
import math
import re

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

DAY = 16
PART = 1

s = get_input(DAY).strip() # the daily input is stored in s
e = get_example(DAY).strip() # the daily example input is stored in e

inputContent = e

# =================================================================== #

pressure = 0
opened = []
pipe = {}

class MaxHeap:
 
    def __init__(self, maxsize):
         
        self.maxsize = maxsize
        self.size = 0
        self.Heap = [0] * (self.maxsize + 1)
        self.Heap[0] = "  "
        self.FRONT = 1
        self.content = []
 
    # Function to return the position of
    # parent for the node currently
    # at pos
    def parent(self, pos):
         
        return pos // 2
 
    # Function to return the position of
    # the left child for the node currently
    # at pos
    def leftChild(self, pos):
         
        return 2 * pos
 
    # Function to return the position of
    # the right child for the node currently
    # at pos
    def rightChild(self, pos):
         
        return (2 * pos) + 1
 
    # Function that returns true if the passed
    # node is a leaf node
    def isLeaf(self, pos):
         
        if pos >= (self.size//2) and pos <= self.size:
            return True
        return False
 
    # Function to swap two nodes of the heap
    def swap(self, fpos, spos):
         
        self.Heap[fpos], self.Heap[spos] = (self.Heap[spos],
                                            self.Heap[fpos])
 
    # Function to heapify the node at pos
    def maxHeapify(self, pos):
 
        # If the node is a non-leaf node and smaller
        # than any of its child
        if not self.isLeaf(pos):
            if (pipe[self.Heap[pos]].rate < pipe[self.Heap[self.leftChild(pos)]].rate or
                pipe[self.Heap[pos]].rate < pipe[self.Heap[self.rightChild(pos)]].rate):
 
                # Swap with the left child and heapify
                # the left child
                if (pipe[self.Heap[self.leftChild(pos)]].rate >
                    pipe[self.Heap[self.rightChild(pos)]].rate):
                    self.swap(pos, self.leftChild(pos))
                    self.maxHeapify(self.leftChild(pos))
 
                # Swap with the right child and heapify
                # the right child
                else:
                    self.swap(pos, self.rightChild(pos))
                    self.maxHeapify(self.rightChild(pos))
 
    # Function to insert a node into the heap
    def insert(self, element):

        if self.size >= self.maxsize:
            return
        self.size += 1
        self.Heap[self.size] = element
        self.content.append(element)

        current = self.size

        while (pipe[self.Heap[current]].rate > pipe[self.Heap[self.parent(current)]].rate):
            self.swap(current, self.parent(current))
            current = self.parent(current)
 
    # Function to print the contents of the heap
    def Print(self):
         
        for i in range(1, (self.size // 2) + 1):
            print(str(self.Heap[i]) +
                  " : " + str(self.Heap[2 * i]) +
                  " | " + str(self.Heap[2 * i + 1]))
 
    # Function to remove and return the maximum
    # element from the heap
    def extractMax(self):
 
        popped = self.Heap[self.FRONT]
        self.Heap[self.FRONT] = self.Heap[self.size]
        self.size -= 1
        self.maxHeapify(self.FRONT)
         
        return popped

class Valve:

    def __init__(self, name, rate, adjList):
        self.name = name
        self.rate = rate
        self.adj = adjList
        self.visited = False
        self.previous = None

def printOpenValves():

    if len(opened) > 1:

        print("Valves", end = " ")
        
        for openValveIndex, openValve in enumerate(opened):
            if openValveIndex == 0:
                print(f"{openValve.name}", end = " ")
            else:
                print(f"and {openValve.name}", end = " ")

        print(f"are open, releasing {pressure} pressure.")
        
    elif len(opened) == 1:
        print(f"Valve {opened[0].name} is open, releasing {pressure} pressure.")
    else:
        print(f"No valves are open.")

pathFound = []


def findPath(source, target, path):
    global pathFound

    for v in source.adj:

        if pipe[v] in path:
            continue

        path.append(pipe[v])
        if v == target.name and (len(pathFound) == 0 or len(path) < len(pathFound)):
            path.pop(0)
            pathFound = path[:]
            return
        else:
            findPath(pipe[v], target, path)

for i, line in enumerate(inputContent.split("\n")):

    m = re.search("Valve (.{2}) has flow rate=(\d+); tunnels? leads? to valves? (.+)", line)
    pipe[m.group(1)] = Valve(m.group(1), int(m.group(2)), m.group(3).split(", "))

pipe["  "] = Valve("  ", sys.maxsize, [])
currValve = pipe["AA"]
minute = 0
toVisit = MaxHeap(len(pipe))
nextBest = None

while minute < 30:

    minute += 1

    print(f"== Minute {minute} ==")
    printOpenValves()

    if not currValve.visited:
        for v in currValve.adj:
            if v not in toVisit.content:
                toVisit.insert(v)
                if nextBest != None and pipe[v].rate > nextBest.rate:
                    nextBest = pipe[v]

    currValve.visited = True

    toVisit.Print()

    if nextBest == None:
        nextBest = pipe[toVisit.extractMax()]

    if nextBest.rate <= currValve.rate:
        if currValve not in opened:
            print(f"You open valve {currValve.name}.")
            pressure += currValve.rate
            opened.append(currValve)
            print()
            continue
    
    if nextBest.name in currValve.adj:
        print(f"You move to valve {nextBest.name}.")
        currValve = nextBest
        nextBest = None
    else:

        pathFound = []
        findPath(currValve, nextBest, [currValve])

        next = pathFound[0]

        print(f"You move to valve {next.name}. ({nextBest.name})")
        currValve = next

    print()

# =================================================================== #

submit(DAY, PART, ans)