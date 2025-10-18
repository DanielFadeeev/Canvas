from tkinter import *

root = Tk()
c = Canvas(root, width=180, height=200, bg="white")
c.pack()

c.create_polygon(35,150, 35,95, 18,95, 90,48, 162,95, 145,95, 145,150, fill="#cfe8f7", outline="")

c.create_oval(120,18,160,58, fill="#ffa500", outline="")

for x in range(-12, 192, 18):
    c.create_arc(x-16, 158, x+16, 198, start=200, extent=160,
                 style=ARC, outline="#1e8f2f", width=3)

root.mainloop()
