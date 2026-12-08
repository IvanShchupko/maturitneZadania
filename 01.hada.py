import tkinter as tk
s,v = 400,400
c = tk.Canvas(width=s,height=v)
c.pack()

def pohyb():
    global x,y, coords, narazil
    x,y = x+1*smer[0],y+1*smer[1]
    c.create_line(x,y,x+1*smer[0],y+1*smer[1])
    for cord in coords:
        if cord[0] == x and cord[1] == y:
            narazil = False
    if narazil:
        coords.append([x,y])
        c.after(20,pohyb)

def stlac(event):
    global smer
    if event.keysym == "Up":
        smer = [0,-1]
    elif event.keysym == "Down":
        smer = [0,1]
    elif event.keysym == "Right":
        smer = [1,0]
    elif event.keysym == "Left":
        smer = [-1,0]

smer = [0,-1]
x,y = s//2,v//2
coords = [[x,y],[x-1*smer[0],y-1*smer[1]]]
narazil = True
c.create_line(coords)
pohyb()

c.bind_all("<Key>",stlac)

c.mainloop()
