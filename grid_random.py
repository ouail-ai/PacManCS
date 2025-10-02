
from random import *

def voisins(i,j,grid):#grid est carré
    n=len(grid)
    P=[]
    for c in [0,3,-3]:
        for d in [0,3,-3]:
            if (c!=0 or d!=0) and 0<=(i+c)<n and 0<=(j+d)<n:
                P.append([i+c,j+d])
    return P

def generer_map():#retourne une grille (30*30) d'éléments ('black'+ 'blue)
    map=[['blue' for i in range(30)] for j in range(30)]
    for k in range(10):
        for kk in range(10):
            map[3*k+1][3*kk+1]='black'
    front=[]
    a=randint(0,9)
    b=randint(0,9)
    #map[a][b]='black'
    ouvert=[[3*a+1,3*b+1]]
    front.extend(voisins(3*a+1,3*b+1,map))
    while front:
        l=[]
        a,b=front.pop(randint(0,len(front)-1))
        map[a][b]='black'
        ouvert.append([a,b])
        V=voisins(a,b,map)

        for v in V:
            if v not in ouvert:
                front.append(v)
            else:
                l.append(v)
        i,j=choice(l)
        if i==a:
            map[i][min(b,j)+1]='black'
            map[i][min(b,j)+2]='black'
        elif j==b:
            map[min(a,i)+1][j]='black'
            map[min(a,i)+2][j]='black'

    return map

def connected(grid,i,j):#grid est carré
    n=len(grid)
    if i in [0,n-1] or j in [0,n-1]:
        return False
    P=[]
    P.append(grid[i][j-1]=='black')
    P.append(grid[i-1][j]=='black')
    P.append(grid[i][j+1]=='black')
    P.append(grid[i+1][j]=='black')
    if P.count(True)<2: return False
    return True

def jouable(grid):
    n=len(grid)
    #connectivité
    for i in range(n):
        for j in range(n):
            if grid[i][j]=='black':
                if not connected(grid,i,j):
                    return False
    return True

def gen_am_map():
    X=generer_map()
    for i in range(14,18):
        for j in [11,19]:
            X[i][j]='blue'
    for i in range(14,17):
        for j in range(12,19):
            X[i][j]='black'
    while not jouable(X):
        X=generer_map()
        for i in range(14,18):
            for j in [11,19]:
                X[i][j]='blue'
        for j in range(11,20):
            X[17][j]='blue'
            X[18][j]='blue'
        for i in range(14,17):
            for j in range(12,19):
                X[i][j]='black'
    count = 0            
    for i in range(len(X)):
        for j in range(len(X[i])):
            if X[i][j]=='black':
                X[i][j]="yellow"

    
    X[1][7]='pac'
    X[16][13]='monstre0'
    X[16][15]='monstre1'
    X[16][16]='monstre2'
    X[16][14]='monstre3'
    X[1][1]='bonus'
    X[1][28]='bonus'
    X[28][28]='bonus'
    X[28][1]='bonus'
    X[13][13] = "black"

    return X


   
