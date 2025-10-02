import tkinter as tk
from tkinter import Canvas
from PIL import ImageGrab
from grid_random import gen_am_map

GRID_SIZE = 30
CELL_SIZE = 20

def generate():
    grid = gen_am_map()

    def generate_image():
        root.update() 
        x = root.winfo_rootx()
        y = root.winfo_rooty()
        screenshot = ImageGrab.grab(bbox=(x+2, y+2, x + 598, y + 598))
        screenshot.save("graphics/maps/map.png")
        print("Screenshot saved successfully.")
        root.destroy()
        
    root = tk.Tk()
    root.geometry(f"{600}x{600}+{350}+{50}")
    root.geometry(f"{CELL_SIZE * GRID_SIZE}x{CELL_SIZE * GRID_SIZE}")

    canvas = Canvas(root, width=CELL_SIZE * GRID_SIZE, height=CELL_SIZE * GRID_SIZE, bg="blue")
    canvas.pack()

    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            canvas.create_line(CELL_SIZE * i, 0, CELL_SIZE * i, CELL_SIZE * GRID_SIZE)
            canvas.create_line(0, CELL_SIZE * j, CELL_SIZE * GRID_SIZE, CELL_SIZE * j)
            
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in ["black","pac","yellow","bonus"] or grid[i][j][:7]=="monstre":
                label = tk.Label(root,bg='Black')
                label.place(x=20*i,y=20*j,width = 20,height=20)
                
    root.after(1000, generate_image)

    root.mainloop()
    
    return grid
#generate()
