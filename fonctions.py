from random import choice
from math import *
import heapq

def pos_to_pixel(X):
    return(X[0]*20+10,X[1]*20+10)

def detect_pac(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 'pac':
                return (i,j)
            
def move_possible_pac(grid,d):
    i,j=detect_pac(grid)
    if d == 'up':
        j-=1
    if d == 'down':
        j+=1
    if d == 'right':
        i+=1
    if d == 'left':
        i-=1
    return not(grid[i][j] == 'blue')

def move_rect(pac_rect,step,d):
    if d == 'up':
        pac_rect.y-=step
    if d == 'down':
        pac_rect.y+=step
    if d == 'left':
        pac_rect.x-=step 
    if d == 'right':
        pac_rect.x+=step
        
def random_fantome(grid,i,c,rect):
    l = []
    h = 0
    if c == 'up':
        if rect.center[0] % 20 == 10 and rect.center[1] % 20 == 10 and move_possible_monstre(grid,i,c) :
            d = 'up'
        else:
            l.append('up')
            h = 1
    if c == 'down':
        if rect.center[0] % 20 == 10 and rect.center[1] % 20 == 10 and move_possible_monstre(grid,i,c) :
            d = 'down'
        else:
            l.append('down')
            h = 1
    if c == 'left':
        if rect.center[0] % 20 == 10 and rect.center[1] % 20 == 10 and move_possible_monstre(grid,i,c):
            d='left'
        else:
            l.append('left')
            h=1
    if c == 'right':
        if rect.center[0] % 20 == 10 and rect.center[1] % 20 == 10 and move_possible_monstre(grid,i,c):    
            d = 'right'
        else:
            l.append('right')
            h = 1
    return(l,h)

def detect_monstre(grid,l):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in ['monstre'+str(l),'blue_monstre'+str(l)]:
                return (i,j)

def detect_all_monsters(grid,k):
    return ['monstre'+str(l) for l in range(4) if l!=k]

def move_possible_monstre(grid,l,d):
    i,j = detect_monstre(grid,l)
    if d == 'up':
        j-=1
    if d == 'down':
        j+=1
    if d == 'right':
        i+=1
    if d == 'left':
        i-=1
    return not(grid[i][j] == 'blue' or grid[i][j] in detect_all_monsters(grid,l))

def prochaine_case(i,j,d):
    if d == 'up':
        j-=1
    if d == 'down':
        j+=1
    if d == 'right':
        i+=1
    if d == 'left':
        i-=1
    return (i,j)

def ancienn_case(i,j,d):
    if d == 'up':
        j+=1
    if d == 'down':
        j-=1
    if d == 'right':
        i-=1
    if d == 'left':
        i+=1
    return (i,j)

def distance_minimal(i,j,rect,d):
    i,j=prochaine_case(i,j,d)
    test= abs(rect.center[0]-(20*i+10))<20 and abs(rect.center[1]-(20*j+10))<20
    return not(test)

def test_distance(grid,i,recta,l,d):
    h,k = detect_monstre(grid,i)
    l=[distance_minimal(h,k,recta,d) for recta in l]
    return l == [True for _ in range(len(l))]

def detect_yellow(grid):
    l = []
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 'yellow':
                l.append((i,j))
    return l

def detect_bonus(grid):
    l = []
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 'bonus':
                l.append((i,j))
    return l

def monstre_or_blue(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in detect_all_monsters(grid,5):
                return 'monstre'
    return 'blue'

def distance_test(i,j,x,y):
    return (x-i)**2+(y-j)**2

def is_valid(i, j, grid,h=''):
    rows = len(grid)
    cols = len(grid[0])
    if h=='monstre':
        return 0 <= i < rows and 0 <= j < cols and grid[i][j] != 'blue' and (i,j)!=(13,13)
    return 0 <= i < rows and 0 <= j < cols and grid[i][j] != 'blue'
def heuristic(i, j, end):
    return abs(end[0] - i) + abs(end[1] - j)

def chemin_poss(grid, start, end,h=''):
    directions = [(0, 1, 'up'), (0, -1, 'down'), (1, 0, 'left'), (-1, 0, 'right')]
    rows = len(grid)
    cols = len(grid[0])

    pq = []
    heapq.heappush(pq, (0, start))
    cost_so_far = {start: 0}
    came_from = {}

    while pq:
        current_cost, current = heapq.heappop(pq)

        if current == end:
            path = []
            while current in came_from:
                previous = came_from[current]
                for di, dj, direction in directions:
                    if current[0] + di == previous[0] and current[1] + dj == previous[1]:
                        path.append(direction)
                        break
                current = previous
            return path[::-1]

        for di, dj, _ in directions:
            new_i, new_j = current[0] + di, current[1] + dj
            new_cost = current_cost + 1

            if is_valid(new_i, new_j, grid,h) and ((new_i, new_j) not in cost_so_far or new_cost < cost_so_far[(new_i, new_j)]):
                cost_so_far[(new_i, new_j)] = new_cost
                priority = new_cost + heuristic(new_i, new_j, end)
                heapq.heappush(pq, (priority, (new_i, new_j)))
                came_from[(new_i, new_j)] = current

    return None

def move_possible_monstre_level2(grid,l,d):
    i,j=detect_monstre(grid,l)
    if d =='up':
        j-=1
    if d=='down':
        j+=1
    if d=='right':
        i+=1
    if d=='left':
        i-=1
    return not(grid[i][j]=='blue' or grid[i][j] in detect_all_monsters(grid,l) or (i,j)==(13,13))

def move_possible_pac_level2(grid,d):
    i,j=detect_pac(grid)
    if d=='up':
        j-=1
    if d=='down':
        j+=1
    if d=='right':
        i+=1
    if d=='left':
        i-=1
    return not(grid[i][j]=='blue' or (i,j)==(13,13))

def monstre_or_blue_level2(grid,num):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j]=='monstre'+str(num):
                return 'monstre'
    return 'blue'