import pygame,sys
from pygame.display import *


def adapter_matrice(grid): #grid est carré
    assert(len(grid)==len(grid[0]))
    assert(len(grid)==30)
    pas=20
    M=[[0 for i in range(600)] for i in range(600)]
    for i in range(600):
        for j in range(600):
            M[i][j]=grid[i//pas][j//pas]
    return M

#####veuillez vérifier les conditions entre les lignes 30 et 42

size=w,h=600,600
def verifier_map(grid):
    Cf=[0,0,0]
    pygame.init()
    screen=pygame.display.set_mode(size)
    screen.fill(Cf)
    p='continue'
    while p!='lost':

        M=adapter_matrice(grid)
        for i in range(600):
            for j in range(600):
                o=M[i][j]
                if o=='blue':
                    d=(0,0,255)
                elif o=='yellow':
                    d=(255,255,255)
                elif o=='big_yellow':
                    d=(239,200,0)
                elif o=='m':
                    d=(255,255,255)
                elif o=='bm':
                    d=(0,255,255)
                elif o=='black':
                    d=(0,0,0)
                elif o=='p':
                    d=(255,255,0)

                screen.set_at((j,i), d)
        flip()

        #boutons:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.display.quit()
                sys.exit()

