from fonctions import *
from random import choice
import pygame as pyg
from save_random_map import generate
from grid_default import grid as grid_default 
import sys
from sound_opening import main,draw_text,blanc,background_image
from time import sleep
from sound import *

def move_random_fantome1(grid,monstre_rect,step,i):# i numero du monstre
    mouvement=['up','down','left','right']
    global aleatoire ,c,active_game,active_monstre,score
    s=aleatoire[i]
    t,k=random_fantome(grid,i,c,monstre_rect)
    rectangles=[rectangle[j] for j in range(4) if j!=i]

    if move_possible_monstre(grid,i,s) and test_distance(grid,i,rectangle[i],rectangles,s) :
        #test_distance pou savoir si deux monstres veulent aller à la même case au même temps
        (newi,newj)=prochaine_case(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1],s)
        move_rect(monstre_rect,step,s)
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 :
            
            if grid[newi][newj]=='pac' and monstre_or_blue(grid)=='monstre':
                active_game=False
            if grid[newi][newj]=='pac' and monstre_or_blue(grid)=='blue':
                active_monstre[i]=False
                score+=200
                
                xi,yi=(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1])
                grid[xi][yi]='black'
                eyes_pos[i]=(newi,newj)
                
            else:    
                move_monstre(grid,i,s)
    else:
        s=choice(mouvement)
        aleatoire[i]=s

    if k==1:
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 and active_monstre[i]:
            if move_possible_monstre(grid,i,t[-1]):
                s=t[-1]
                aleatoire[i]=s

def move_random_fantome2(grid,monstre_rect,step,i):# i numero du monstre
    mouvement=['up','down','left','right']
    global aleatoire ,c,active_game,active_monstre,score
    
    t,k=random_fantome(grid,i,c,monstre_rect)
    rectangles=[rectangle[j] for j in range(4) if j!=i]
    xpac,ypac=detect_pac(grid)
    xm,ym=detect_monstre(grid,i)
    s=aleatoire[i]
    if monstre_or_blue_level2(grid,i)=='monstre':
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 :
            if xpac==xm:
                if ypac>ym:
                    s='down'
                else:
                    s='up'
            
            elif ypac==ym:
                if xpac>xm:
                    s='right'
                else:
                    s='left'
            if not (move_possible_monstre_level2(grid,i,s)):
                s=choice(mouvement)
            aleatoire[i]=s
    if move_possible_monstre_level2(grid,i,s) and test_distance(grid,i,rectangle[i],rectangles,s) :
        #test_distance pou savoir si deux monstres veulent aller à la même case au même temps
        (newi,newj)=prochaine_case(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1],s)
        move_rect(monstre_rect,step,s)
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 :
            
            if grid[newi][newj]=='pac' and monstre_or_blue_level2(grid,i)=='monstre':
                active_game=False
            if grid[newi][newj]=='pac' and monstre_or_blue_level2(grid,i)=='blue':
                active_monstre[i]=False
                score+=200

                
                xi,yi=(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1])
                grid[xi][yi]='black'
                eyes_pos[i]=(newi,newj)
                
            else:    
                move_monstre(grid,i,s)
    else:
        s=choice(mouvement)
        aleatoire[i]=s

    if k==1:
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 and active_monstre[i]:
            if move_possible_monstre_level2(grid,i,t[-1]):
                s=t[-1]
                aleatoire[i]=s

def move_fantome3(grid,monstre_rect,step,i):# i numero du monstre
    mouvement=['up','down','left','right']
    global aleatoire ,active_game,active_monstre,score
    rectangles=[rectangle[j] for j in range(4) if j!=i]
    xpac,ypac=detect_pac(grid)
    xm,ym=detect_monstre(grid,i)
    chemin = chemin_poss(grid,detect_monstre(grid,i),detect_pac(grid),'monstre')
    s=aleatoire[i]
    if monstre_or_blue_level2(grid,i)=='monstre':
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 :
            s=chemin[0]
            if not (move_possible_monstre_level2(grid,i,s)):
                s=choice(mouvement)
            aleatoire[i]=s
    if move_possible_monstre_level2(grid,i,s) and test_distance(grid,i,rectangle[i],rectangles,s) :
        #test_distance pou savoir si deux monstres veulent aller à la même case au même temps
        (newi,newj)=prochaine_case(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1],s)
        move_rect(monstre_rect,step,s)
        if monstre_rect.center[0] % 20==10 and monstre_rect.center[1] % 20 ==10 :
            
            if grid[newi][newj]=='pac' and monstre_or_blue_level2(grid,i)=='monstre':
                active_game=False
            if grid[newi][newj]=='pac' and monstre_or_blue_level2(grid,i)=='blue':
                active_monstre[i]=False
                score+=200
               
                xi,yi=(detect_monstre(grid,i)[0],detect_monstre(grid,i)[1])
                grid[xi][yi]='black'
                eyes_pos[i]=(newi,newj)
                
            else:    
                move_monstre(grid,i,s)
    else:
        s=choice(mouvement)
        aleatoire[i]=s

pyg.init()

font = pyg.font.Font('fonts/game_over.ttf', 60)

selected_level = "None"
selected_level = "None"

if selected_level == "None" :
    selected_mode,selected_level = main()


if selected_mode == "Carte par défault" :
    grid = grid_default
    map = "map_default"
    screen=pyg.display.set_mode((560,590))
elif selected_mode == "Carte aléatoire" :
    screen=pyg.display.set_mode((600,630))
    screen.blit(background_image,(0,0))
    draw_text('Loading...', font, blanc, screen, 300, 300)
    pyg.display.update()
    grid = generate()
    map = "map"
    
pyg.mixer.music.stop()

step = 2
step_pac = 2
clock=pyg.time.Clock()
monstre_blue=pyg.image.load('graphics/ghosts/powerup.png').convert_alpha()
monstre_blue=pyg.transform.scale(monstre_blue,(20,20))

monstre1=pyg.image.load('graphics/ghosts/blue.png').convert_alpha()
monstre1=pyg.transform.scale(monstre1,(20,20))
monstre1_rect=monstre1.get_rect(center=pos_to_pixel(detect_monstre(grid,0)))

monstre2=pyg.image.load('graphics/ghosts/orange.png').convert_alpha()
monstre2=pyg.transform.scale(monstre2,(20,20))
monstre2_rect=monstre2.get_rect(center=pos_to_pixel(detect_monstre(grid,1)))

monstre3=pyg.image.load('graphics/ghosts/pink.png').convert_alpha()
monstre3=pyg.transform.scale(monstre3,(20,20))
monstre3_rect=monstre3.get_rect(center=pos_to_pixel(detect_monstre(grid,2)))

monstre4=pyg.image.load('graphics/ghosts/red.png').convert_alpha()
monstre4=pyg.transform.scale(monstre4,(20,20))
monstre4_rect=monstre4.get_rect(center=pos_to_pixel(detect_monstre(grid,3)))

eyes=pyg.image.load('graphics/ghosts/dead.png')
eyes=pyg.transform.scale(eyes,(20,20))

map=pyg.image.load(f'graphics/maps/{map}.png').convert()

pacright=pyg.image.load('graphics/pacman/1.png').convert_alpha()
pacright=pyg.transform.scale(pacright,(20,20))

pacup=pyg.transform.rotate(pacright,90)

pacleft=pyg.transform.rotate(pacup,90)

pacdown=pyg.transform.rotate(pacleft,90)

pac_rect=pacdown.get_rect(center=pos_to_pixel(detect_pac(grid)))

yellow=pyg.image.load('graphics/bonus/yellow.png')
yellow=pyg.transform.scale(yellow,(5,5))

bonus=pyg.image.load('graphics/bonus/bonus.png')
bonus=pyg.transform.scale(bonus,(15,15))


bonus_list = detect_bonus(grid)
test_bonus = [[False for i in range(len(grid))] for _ in range(len(grid))]

for i,j in bonus_list:
    test_bonus[i][j]=True

yellow_list = detect_yellow(grid)
test_yellow = [[False for i in range(len(grid))] for _ in range(len(grid[i]))]

for i,j in yellow_list:
    test_yellow[i][j]=True


def move_pac(grid,d):
    global eat_bonus,time,dead,score,sound_siren
    i,j=detect_pac(grid)
    grid[i][j]='black'
    if d=='up':
        j-=1
    if d=='down':
        j+=1
    if d=='right':
        i+=1
    if d=='left':
        i-=1
    if test_bonus[i][j]==True:
        eat_bonus=True
        sound_siren = True
        dead=[False,False,False,False]
        time=0 #réinitialiser le time à 0
    grid[i][j]='pac'
    if test_yellow[i][j] == True:
        score+=10
        candy_sound_play()
        test_yellow[i][j]=False
    
    if test_bonus[i][j] == True:
        score+=100
        pacman_fruit_sound_play()
        test_bonus[i][j]=False
    return grid

def move_monstre(grid,num,d):
    global eat_bonus,dead
    i,j=detect_monstre(grid,num)
    #num c le numéro du monstre à détecter
    if (i,j) in yellow_list and test_yellow[i][j]==True:
        grid[i][j]='yellow'
    elif (i,j) in bonus_list and test_bonus[i][j]==True:
        grid[i][j]='bonus'
    else:
        grid[i][j]='black'
    if d=='up':
        j-=1
    if d=='down':
        j+=1
    if d=='right':
        i+=1
    if d=='left':
        i-=1
    if eat_bonus and dead[num]==False:
        grid[i][j]='blue_monstre'+str(num)
    else:
        grid[i][j]='monstre'+str(num)

    return grid

rectangle = [monstre1_rect,monstre2_rect,monstre3_rect,monstre4_rect]    
mouvement = ['up','down','left','right']
aleatoire = [choice(mouvement) for _ in range(4)]
active_game = True
eat_bonus = False
active_monstre = [True for _ in range(4)]

monstres = [monstre1,monstre2,monstre3,monstre4]
blue = ['blue_monstre'+str(l) for l in range(4)]
planned_direction = []
test_planned_direction= 0
d = None
time = 0
score = 0
chemin = [[],[],[],[]]
counter = 0
counter_list = [0,0,0,0]
eyes_pos = [(0,0) for _ in range(4)]
eyes_rect = [0,0,0,0]
dead = [False,False,False,False]

opening = True
sound_siren = True
die_sound = True

while True:
    
    for event in pyg.event.get():
        if event.type==pyg.QUIT:
            pyg.quit()
            exit()
    screen.fill("black")
    screen.blit(map,(0,0))
    
    # le mouvement du pac
    if active_game==True:  
             
        keys=pyg.key.get_pressed() 
        if keys[pyg.K_UP]:
            if pac_rect.center[0] % 20==10 and pac_rect.center[1] % 20 == 10 and (move_possible_pac(grid,'up')):
                d='up'
            else:
                planned_direction.append('up')
                test_planned_direction = 1      
        if keys[pyg.K_DOWN]:
            if pac_rect.center[0] % 20==10 and pac_rect.center[1] % 20 == 10 and (move_possible_pac(grid,'down')):
                d='down'
            else:
                planned_direction.append('down')
                test_planned_direction = 1     
        if keys[pyg.K_LEFT]:
            if pac_rect.center[0] % 20==10 and pac_rect.center[1] % 20 == 10 and (move_possible_pac(grid,'left')):
                d='left'
            else:
                planned_direction.append('left')
                test_planned_direction = 1       
        if keys[pyg.K_RIGHT]:
            if pac_rect.center[0] % 20 == 10 and pac_rect.center[1] % 20 == 10 and (move_possible_pac(grid,'right')):    
                d='right'
            else:
                planned_direction.append('right')
                test_planned_direction = 1
        
        
        if move_possible_pac_level2(grid,d):
            move_rect(pac_rect,step_pac,d)
            if pac_rect.center[0] % 20 == 10 and pac_rect.center[1] % 20 == 10:
                (i,j)=prochaine_case(detect_pac(grid)[0],detect_pac(grid)[1],d)
                if grid[i][j] in detect_all_monsters(grid,4):
                    active_game = False
                else:
                    if grid[i][j] in blue:
                        num = int(grid[i][j][-1])
                        active_monstre[num] = False
                        score+=200
                        eyes_pos[num] = (i,j)
                        grid[i][j] = 'black'
                    move_pac(grid,d)
                    
        if test_planned_direction == 1:
            if pac_rect.center[0] % 20 == 10 and pac_rect.center[1] % 20 == 10 and move_possible_pac(grid,planned_direction[-1]):
                d = planned_direction[-1]
                test_planned_direction = 0
    
                
    # pour adapter l'image du pacman avec la direction choisie
    if d == None: #pour l'initialisation car d=None au début
        screen.blit(pacdown,pac_rect)
    if d == 'up':
        screen.blit(pacup,pac_rect)
    if d == 'down':
        screen.blit(pacdown,pac_rect)
    if d == 'right':
        screen.blit(pacright,pac_rect)
    if d == 'left':
        screen.blit(pacleft,pac_rect)

    c=choice(mouvement)#on l'utilise dans move_random_fantome1
    
    # le mouvement des monstres
    if selected_level == "Niveau 1" :
        if active_game and active_monstre[0]:
            move_random_fantome1(grid,monstre1_rect,step,0)
        if active_game and active_monstre[1]:
            move_random_fantome1(grid,monstre2_rect,step,1)
        if active_game and active_monstre[2]:
            move_random_fantome1(grid,monstre3_rect,step,2)
        if active_game and active_monstre[3]:
            move_random_fantome1(grid,monstre4_rect,step,3)
    elif selected_level == "Niveau 2" :
        if active_game and active_monstre[0]:
            move_random_fantome2(grid,monstre1_rect,step,0)
        if active_game and active_monstre[1]:
            move_random_fantome2(grid,monstre2_rect,step,1)
        if active_game and active_monstre[2]:
            move_random_fantome2(grid,monstre3_rect,step,2)
        if active_game and active_monstre[3]:
            move_random_fantome2(grid,monstre4_rect,step,3)
    elif selected_level == "Niveau 3":
        if active_game and active_monstre[0]:
            move_fantome3(grid,monstre1_rect,step,0)
        if active_game and active_monstre[1]:
            move_fantome3(grid,monstre2_rect,step,1)
        if active_game and active_monstre[2]:
            move_fantome3(grid,monstre3_rect,step,2)
        if active_game and active_monstre[3]:
            move_fantome3(grid,monstre4_rect,step,3)
        
    #l'affichage des petites cercles jaunes
    yellow_rect = [yellow.get_rect(center=(20*i+10,20*j+10)) for (i,j) in yellow_list if test_yellow[i][j]==True]
    for rect in yellow_rect:
        screen.blit(yellow,rect)
        
    #l'affichage des bonus
    bonus_rect = [bonus.get_rect(center=(20*i+10,20*j+10)) for (i,j) in bonus_list if test_bonus[i][j]==True]
    for rect in bonus_rect:
        screen.blit(bonus,rect)

    #la transformation des monstre en blue
    if eat_bonus and time<=480:
        if sound_siren:
            siren_sound_play()
            sound_siren = False
        for i in range(4):
            if active_monstre[i] and dead[i]==False:
                screen.blit(monstre_blue,rectangle[i])
        
            if active_monstre[i] and dead[i]==True:
                screen.blit(monstres[i],rectangle[i])
        time+=1
    else:
        sound_siren = True
        if active_monstre[0]:
            screen.blit(monstre1,monstre1_rect)
        if active_monstre[1]:
            screen.blit(monstre2,monstre2_rect)
        if active_monstre[2]:    
            screen.blit(monstre3,monstre3_rect)
        if active_monstre[3]:    
            screen.blit(monstre4,monstre4_rect)
        eat_bonus=False
        dead=[False,False,False,False]
        
        
    # pour 'Dead Ghost' on affiche des yeux qui retournent à une position spécifique
    for numero in range(4):
        if eyes_pos[numero]!=(0,0):
           
            chemin[numero]=chemin_poss(grid,eyes_pos[numero],(13,13))
               
            if eyes_rect[numero]==0:
                eyes_rect[numero]=eyes.get_rect(center=(eyes_pos[numero][0]*20+10,eyes_pos[numero][1]*20+10))
            
            if counter_list[numero]<len(chemin[numero]):
                dir=chemin[numero][counter_list[numero]]
                move_rect(eyes_rect[numero],step,dir)
                if eyes_rect[numero].center[0] %20==10 and eyes_rect[numero].center[1] %20==10:
                    counter_list[numero]+=1
                screen.blit(eyes,eyes_rect[numero])
            if counter_list[numero]==len(chemin[numero]):
                
                (i,j)=(13,13)
                if grid[13][13]=='black':
                    active_monstre[numero]=True
                    grid[i][j]='monstre'+str(numero)
                    rectangle[numero].center=(20*i+10,20*j+10)
                    eyes_pos[numero]=(0,0)
                    counter_list[numero]=0
                    eyes_rect[numero]=0
                    dead[numero]=True
                    
    # quand tous les cerles jaunes mangés , le jeu est fini
    if detect_yellow(grid)==[]:
        active_game=False
        
    if selected_mode == "Carte par défault":
        draw_text(f"Score : {score}", font, blanc, screen, 280 , 570)
    else :
        draw_text(f"Score : {score}", font, blanc, screen, 300 , 610)
        
    if not active_game :
        if detect_yellow(grid) == []:
            screen.blit(background_image,(0,0))
            draw_text("You Won!",font,blanc,screen,300,300)
        else :
            if die_sound :
                pacman_die_sound_play()
                die_sound = False
            draw_text("Game Over!",font,blanc,screen,300,300)

    pyg.display.update()
    if opening :
        opening_music_play()
        sleep(5)
        opening = False
    clock.tick(60)

