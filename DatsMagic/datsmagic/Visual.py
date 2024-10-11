from datsmagic.WorldData import WorldData
from tkinter import *

root = Tk()

can = Canvas(width=1000, height=1000)
can.pack()

for i in WorldData.enemies:


root.mainloop()