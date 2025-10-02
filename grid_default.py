import tkinter as tk

grid=[['blue' for _ in range(28)] for _ in range(28)]

window=tk.Tk()
window.geometry('610x610')

frame=tk.Frame(window,padx=25,pady=25)
frame.pack()

canvas=tk.Canvas(frame,width=560,height=560,bg='blue')
canvas.pack()


for i in range(28):
    canvas.create_line((i*20,0),(i*20,560),width=2)
    
for i in range(28):
    canvas.create_line((0,i*20),(560,i*20),width=2)
    
for i in range(1,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=20,width=20,height=20)
    grid[i][1]='yellow'
    
    label1=tk.Label(frame,text='',bg='black')
    label1.place(x=20*(14+i),y=20,width=20,height=20)
    grid[14+i][1]='yellow'

for i in range(1,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=5*20,width=20,height=20)
    grid[i][5]='yellow'
    
for i in range(1,6):
    if i!=7:
        label=tk.Label(frame,text='',bg='black')
        label.place(x=20*i,y=8*20,width=20,height=20)
        grid[i][8]='yellow'
        
        label3=tk.Label(frame,text='',bg='black')
        label3.place(x=20*(i+20),y=8*20,width=20,height=20)
        grid[i+20][8]='yellow'
        
    label1=tk.Label(frame,text='',bg='black')
    label1.place(x=20,y=20*i,width=20,height=20)
    grid[1][i]='yellow'
    
    label2=tk.Label(frame,text='',bg='black')
    label2.place(x=26*20,y=20*i,width=20,height=20)
    grid[26][i]='yellow'
    
for i in range(1,26):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*7,y=i*20,width=20,height=20)
    grid[7][i]='yellow'
    
    label1=tk.Label(frame,text='',bg='black')
    label1.place(x=20*20,y=i*20,width=20,height=20)
    grid[20][i]='yellow'


for i in range(1,6):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*12,y=i*20,width=20,height=20)
    grid[12][i]='yellow'
    
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*15,y=i*20,width=20,height=20)
    grid[15][i]='yellow'

for i in range(12,17):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*10,y=i*20,width=20,height=20)
    grid[10][i]='yellow'
    
for j in range(12,16):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*j,y=14*20,width=20,height=20)
    grid[j][14]='yellow'
    
for i in range(12,17):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*17,y=i*20,width=20,height=20)
    grid[17][i]='yellow'
    
for j in range(10,18):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*j,y=12*20,width=20,height=20)
    grid[j][12]='yellow'
    
for j in range(10,18):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*j,y=16*20,width=20,height=20)
    grid[j][16]='yellow'
    
for j in range(1,11):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*j,y=14*20,width=20,height=20)
    grid[j][14]='yellow'
    
for j in range(18,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*j,y=14*20,width=20,height=20)
    grid[j][14]='yellow'
    
for i in range(2,12):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=3*20,width=20,height=20)
    grid[i][3]='yellow'
    
for i in range(15,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=3*20,width=20,height=20)
    grid[i][3]='yellow'
    
for i in range(15,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=26*20,width=20,height=20)
    grid[i][26]='yellow'
    
for i in range(1,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=26*20,width=20,height=20)
    grid[i][26]='yellow'
    
for i in range(1,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=24*20,width=20,height=20)
    grid[i][24]='yellow'
    
for i in range(1,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=22*20,width=20,height=20)
    grid[i][22]='yellow'
    
for i in range(15,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=22*20,width=20,height=20)
    grid[i][22]='yellow'
    
for i in range(15,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=24*20,width=20,height=20)
    grid[i][24]='yellow'
    
for i in range(22,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*1,y=i*20,width=20,height=20)
    grid[1][i]='yellow'
    
for i in range(22,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*12,y=i*20,width=20,height=20)
    grid[12][i]='yellow'

for i in range(22,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*15,y=i*20,width=20,height=20)
    grid[15][i]='yellow'

for i in range(22,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*26,y=i*20,width=20,height=20)
    grid[26][i]='yellow'

for i in range(17,20):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*12,y=i*20,width=20,height=20)
    grid[12][i]='yellow'

for i in range(9,12):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*12,y=i*20,width=20,height=20)
    grid[12][i]='yellow'

for i in range(9,12):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*15,y=i*20,width=20,height=20)
    grid[15][i]='yellow'

for i in range(17,20):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*15,y=i*20,width=20,height=20)
    grid[15][i]='yellow'

for i in range(10,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=19*20,width=20,height=20)
    grid[i][19]='yellow'

for i in range(15,18):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=19*20,width=20,height=20)
    grid[i][19]='yellow'
    
for i in range(15,18):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=9*20,width=20,height=20)
    grid[i][9]='yellow'
    
for i in range(10,13):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=9*20,width=20,height=20)
    grid[i][9]='yellow'
    
for i in range(6,9):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*10,y=i*20,width=20,height=20)
    grid[10][i]='yellow'
    
for i in range(6,9):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*17,y=i*20,width=20,height=20)
    grid[17][i]='yellow'

for i in range(19,22):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*17,y=i*20,width=20,height=20)
    grid[17][i]='yellow'

for i in range(19,22):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*10,y=i*20,width=20,height=20)
    grid[10][i]='yellow'

for i in range(13,15):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=22*20,width=20,height=20)
    grid[i][22]='yellow'

for i in range(1,7):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=19*20,width=20,height=20)
    grid[i][19]='yellow'

for i in range(1,7):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=8*20,width=20,height=20)
    grid[i][8]='yellow'

for i in range(21,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=8*20,width=20,height=20)
    grid[i][8]='yellow'

for i in range(21,27):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=19*20,width=20,height=20)
    grid[i][19]='yellow'

for i in range(9,19):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*1,y=i*20,width=20,height=20)
    grid[1][i]='yellow'

for i in range(9,19):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*26,y=i*20,width=20,height=20)
    grid[26][i]='yellow'

for i in range(9,19):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*4,y=i*20,width=20,height=20)
    grid[4][i]='yellow'

for i in range(9,19):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*23,y=i*20,width=20,height=20)
    grid[23][i]='yellow'

for i in range(12,16):
    label=tk.Label(frame,text='',bg='black')
    label.place(x=20*i,y=13*20,width=20,height=20)
    grid[i][13]='yellow'
    
grid[13][22]='pac'
grid[12][12]='monstre0'
grid[12][14]='monstre1'
grid[14][12]='monstre2'
grid[14][14]='monstre3'
grid[1][1]='bonus'
grid[1][26]='bonus'
grid[26][26]='bonus'
grid[26][1]='bonus'
grid[13][13] = "black"

window.destroy()
