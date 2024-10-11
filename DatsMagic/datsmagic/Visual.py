from datsmagic.WorldData import WorldData
from tkinter import *

root = Tk()

can = Canvas(width=10000, height=10000)

for i in WorldData.enemies:
    can.create_oval(i.position.x, i.position.y)

can.pack()

root.mainloop()