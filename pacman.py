direction = "stop"
planned_direction = "stop"
last_direction = "stop"

time_to_eat = False
active_game = True
score = 0
count_eat = 0

def pos_bonus(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in ["BC","SC"]:
                return (i,j)
            
def False_active_game():
    global active_game
    active_game = False
    
def False_time_to_eat():
    global time_to_eat
    time_to_eat = False
    
def add_count_eat():
    global count_eat
    count_eat+=1
    
def pos_pacman(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "PM":
                return (i,j)

def is_move_possible(grid,direction):
    i,j = pos_pacman(grid)
    if direction == "up":
        if grid[i-1][j] == "B":
            return False
    if direction == "down":
        if grid[i+1][j] == "B":
            return False
    if direction == "left":
        if grid[i][j-1] == "B":
            return False
    if direction == "right":
        if grid[i][j+1] == "B":
            return False
    return True

def update_pacman(grid,direction):
    global last_direction,time_to_eat,count_eat,score,active_game
    i,j = pos_pacman(grid)
    move_possible = is_move_possible(grid,direction)
    if direction == "up" and move_possible:
        if grid[i-1][j] == 'SC' :
            score += 100
        if grid[i-1][j] == 'BC' :
            time_to_eat = True
            count_eat = 0
        if grid[i-1][j][:5] == "BG":
            grid[i][j] = " "
            grid[i-1][j] = "PM"
        if grid[i-1][j] in ["G1","G2","G3","G4"]:
            active_game = False
        else :
            grid[i-1][j] = "PM"
            grid[i][j] = " "
        last_direction = "up"
        
    if direction == "down" and move_possible:
        if grid[i+1][j] == 'SC' :
            score += 100
        if grid[i+1][j] == 'BC' :
            time_to_eat = True
            count_eat = 0
        if grid[i+1][j][:5] == "BG":
            grid[i][j] = " "
            grid[i+1][j] = "PM"
        if grid[i+1][j] in ["G1","G2","G3","G4"]:
                active_game = False
        else :
            grid[i+1][j] = "PM"
            grid[i][j] = " "
        last_direction = "down"
        
    if direction == "left" and move_possible:
        if grid[i][j-1] == 'SC' :
            score += 100
        if grid[i][j-1] == 'BC' :
            time_to_eat = True
            count_eat = 0
        if grid[i][j-1][:5] == "BG":
            grid[i][j] = " "
            grid[i][j-1] = "PM"
        if grid[i][j-1] in ["G1","G2","G3","G4"]:
            active_game = False
        else :
            grid[i][j-1] = "PM"
            grid[i][j] = " "
        last_direction = "left"
        
    if direction == "right" and move_possible :
        if grid[i][j+1] == 'SC' :
            score += 100
        if grid[i][j+1] == 'BC' :
            time_to_eat = True
            count_eat = 0
        if grid[i][j+1][:5] == "BG":
            grid[i][j] = " "
            grid[i][j+1] = "PM"
        if grid[i][j+1] in ["G1","G2","G3","G4"]:
            active_game = False
        else :
            grid[i][j+1] = "PM"
            grid[i][j] = " "
        last_direction = "right"
        
    return grid
        
def move_pacman(grid,direction):
    global planned_direction
    if is_move_possible(grid,direction) :
        return (update_pacman(grid,direction))
    elif not (is_move_possible(grid,direction)) and planned_direction!=direction:
        planned_direction = direction
        return grid
    elif not (is_move_possible(grid,planned_direction)):
        return (update_pacman(grid,last_direction))
    elif is_move_possible(grid,planned_direction,):
        return (update_pacman(grid,planned_direction))

