from grid_random import *
from colorama import init, Fore, Style,Back
from pacman import direction, move_pacman
from ghosts import *

import time
import keyboard

init()
grid = gen_am_map()
colors = [Fore.RED, Fore.GREEN, Fore.BLUE, Fore.YELLOW, Fore.MAGENTA, Fore.CYAN, Fore.WHITE, Fore.BLACK]
step = 0

def show_grid(grid):
    n = len(grid)
    long = 3
    res = ""
    for i in range(n):
        for j in range(n):
            car = grid[i][j]
            if grid[i][j]=="B":
                car = ' .'
                car1 = " "*((long-len(car))//2)
                car2 = " "*(long-len(car)-((long-len(car))//2))
                res+=f"{Back.BLUE}{car1}"+f"{colors[7]}{car}"+f"{Back.BLUE}{car2}{Style.RESET_ALL}"
            elif grid[i][j] == "SC":
                car = " *"
                res+=" "*((long-len(car))//2)+f"{colors[1]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
            elif grid[i][j]=="BC":
                car = " O"
                res+=" "*((long-len(car))//2)+f"{colors[6]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
            elif grid[i][j] == " ":
                res+=" "*((long-len(car))//2)+f"{colors[7]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
            elif grid[i][j] == "PM":
                car = " P"
                res+=" "*((long-len(car))//2)+f"{colors[3]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
            elif grid[i][j][:1] == "G":
                car = " G"
                res+=" "*((long-len(car))//2)+f"{colors[0]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
            elif grid[i][j][:2] == "BG":
                car = " BG"
                res+=" "*((long-len(car))//2)+f"{colors[4]}{car}{Style.RESET_ALL}"+" "*(long-len(car)-((long-len(car))//2))
        res+="\n"
    return(res)

def play_game(grid):
    global direction,step
    print(show_grid(grid))
    while True:
        from pacman import active_game as active_game_1
        from ghosts import active_game as active_game_2
        from pacman import time_to_eat,count_eat,False_time_to_eat,add_count_eat,score,pos_bonus,False_active_game
        
        if pos_bonus(grid)== None :
            False_active_game()
        
        if active_game_1 and active_game_2: 
            if keyboard.is_pressed('haut'):
                direction = "up"
            elif keyboard.is_pressed('bas'):
                direction = "down"
            elif keyboard.is_pressed('gauche'):
                direction = "left"
            elif keyboard.is_pressed('droite'):
                direction = "right"
            
            grid = move_pacman(grid,direction)
            
            if not time_to_eat :
                grid = transform_ghost(grid)
                for i in range(1,5):
                    if pos_ghost(grid,i)!=None:
                        grid = move_ghost_random(grid,i)
            else:
                grid = transform_bleu_ghost(grid)
                step += 1
                if step % 2 == 0:
                    for i in range(1,5):
                        if pos_bleughost(grid,i)!=None:
                            grid = move_bleughost_random(grid,i)
                add_count_eat()
                if count_eat >=100:
                    count_eat = 0
                    False_time_to_eat()
            print(show_grid(grid))
            print(score)
        else :
            print("lose")
        time.sleep(1)    
        
play_game(grid)