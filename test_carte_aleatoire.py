from grid_random import*

# O est une carte générée aléatoirement
O=gen_am_map()

### fonctions nécessaires
def voisins_g(grid,i,j):
    P=[]
    if grid[i][j-1]==' ':
        P.append([i,j-1])
    if grid[i-1][j]==' ':
        P.append([i-1,j])
    if grid[i][j+1]==' ':
        P.append([i,j+1])
    if grid[i+1][j]==' ':
        P.append([i+1,j])
    return P

def choisir_min(U,d):
    m=10000000000
    n=len(d)
    for i in range(n):
        for j in range(n):
            if [i,j] in U and d[i][j]<m:
                a,b=i,j
                m=d[i][j]
    return [a,b]

def optimal_path(grid,i,j,x,y):
    P=[]
    Q=[[i,j]]
    d=[[1000000 for i in range(30)] for j in range(30)]
    d[i][j]=0
    pred=[[0 for i in range(30)] for j in range(30)]
    while Q:
        
        a,b=choisir_min(Q,d)
        Q.remove([a,b])
        P.append([a,b])
        for v in voisins_g(grid,a,b):
            if len(P)<2 or v not in P :
                Q.append(v)
                w,z=v
                if d[w][z]>d[a][b]+1:
                    d[w][z]=d[a][b]+1
                    pred[w][z]=[a,b]
        if P[-1]==[x,y]:
            Q=[]
    if pred[x][y]==0: return False
    L=[[x,y]]
    a,b=x,y
    while [a,b]!=[i,j]:
        a,b=pred[a][b]
        L.append([a,b])
    L.reverse()
    return L
    
###la fonction du test principale

def tester_map_aleatoire(map):
    # on sait que [1,1], [28,28],[1,28],[28,1] et [15,15] sont accessibles ('black')
    b=' '
    assert(len(map)==30 and len(map[0])==30)
    assert(map[1][1]==b and map[28][28]==b and map[1][28]==b and map[28][1]==b and map[15][15]==b)
    assert(optimal_path(map,1,1,28,28)!=False)
    print(1)
    assert(optimal_path(map,1,1,1,28)!=False)
    print(2)
    assert(optimal_path(map,1,1,28,1)!=False)
    print(3)
    assert(optimal_path(map,1,1,15,15)!=False)
    print(4)
    print('bon')

tester_map_aleatoire(O)