from random import choice,randint


direction_ghost = direction_ghost = [choice(["up","down","left",'right']) for i in range(4)]
active_game = True

def pos_bleughost(grid,ref):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "BG"+str(ref):
                return (i,j)

def pos_ghost(grid,ref):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "G"+str(ref):
                return (i,j)

def is_move_possible_ghost(grid,direction,ref):
    if not pos_ghost(grid ,ref) == None:
        i,j = pos_ghost(grid ,ref)
    else :
        i,j = pos_bleughost(grid ,ref)
    obstacle_list = ["G1","G2","G3","G4","B","BG1","BG2","BG3","BG4"]
    if direction == "up":
        if grid[i-1][j] in obstacle_list:
            return False
    if direction == "down":
        if grid[i+1][j] in obstacle_list:
            return False
    if direction == "left":
        if grid[i][j-1] in obstacle_list:
            return False
    if direction == "right":
        if grid[i][j+1] in obstacle_list:
            return False
    return True

def move_ghost_random(grid,ref):
    global direction_ghost,active_game
    i,j =pos_ghost(grid,ref)
        
    if not (is_move_possible_ghost(grid,direction_ghost[ref-1],ref)) :
        direction_ghost[ref-1] = choice(["up","down","left","right"])
    else:
        if direction_ghost[ref-1] == "left" :
            if grid[i][j-1]== "PM":
                active_game = False
            else:
                grid[i][j-1],grid[i][j] = grid[i][j],grid[i][j-1]

        if direction_ghost[ref-1] == "right" :
            if grid[i][j+1]== "PM":
                active_game = False
            else:
                grid[i][j+1],grid[i][j] = grid[i][j],grid[i][j+1]
            
        if direction_ghost[ref-1] == "up" :
            if grid[i-1][j]== "PM":
                active_game = False
            else:
                grid[i-1][j],grid[i][j] = grid[i][j],grid[i-1][j]

        if direction_ghost[ref-1] == "down" :
            if grid[i+1][j]== "PM":
                active_game = False
            else:
                grid[i+1][j],grid[i][j] = grid[i][j],grid[i+1][j]
    return grid
                    
def move_bleughost_random(grid,ref) :
    global direction_ghost,active_game
    i,j =pos_bleughost(grid,ref)
    if not (is_move_possible_ghost(grid,direction_ghost[ref-1],ref)) :
        direction_ghost[ref-1] = choice(["up","down","left","right"])
    else:
        if direction_ghost[ref-1] == "left" :
            if grid[i][j-1]== "PM":
                grid[i][j] = " "
            else:
                grid[i][j-1],grid[i][j] = grid[i][j],grid[i][j-1]

        if direction_ghost[ref-1] == "right" :
            if grid[i][j+1]== "PM":
                grid[i][j] = " "
            else:
                grid[i][j+1],grid[i][j] = grid[i][j],grid[i][j+1]
            
        if direction_ghost[ref-1] == "up" :
            if grid[i-1][j]== "PM":
                grid[i][j] = " "
            else:
                grid[i-1][j],grid[i][j] = grid[i][j],grid[i-1][j]

        if direction_ghost[ref-1] == "down" :
            if grid[i+1][j]== "PM":
                grid[i][j] = " "
            else:
                grid[i+1][j],grid[i][j] = grid[i][j],grid[i+1][j]
                
    return(grid)
    
def transform_bleu_ghost(grid):
    n = len(grid)
    for i in range(n):
        for j in range(n):
            if grid[i][j][:1] == "G":
                grid[i][j] = "BG"+grid[i][j][1]
    return grid
   
def transform_ghost(grid):
    n = len(grid)    
    for i in range(n):
        for j in range(n):
            if grid[i][j][:2] == "BG" :
                grid[i][j] = "G"+grid[i][j][2]
    return grid