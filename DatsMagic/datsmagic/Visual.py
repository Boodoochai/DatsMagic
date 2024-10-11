from datsmagic.WorldData import WorldData
# from tkinter import *

def draw(wdata : WorldData):
    root = Tk()

    can = Canvas(width=10000, height=10000)

    for i in wdata.anomalies:
        can.create_oval(i.position.x - i.effective_radius, i.position.y - i.effective_radius,
                        i.position.x + i.effective_radius, i.position.y + i.effective_radius, fill="pink")
        can.create_oval(i.position.x - i.radius, i.position.y - i.radius,
                        i.position.x + i.radius, i.position.y + i.radius, fill="red")
        p = i.position.sum(i.velocity)
        can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last")


    for i in wdata.bounties:
        can.create_oval(i.x - i.radius, i.y - i.radius, i.x + i.radius, i.y + i.radius, fill="yellow")

    for i in wdata.enemies:
        can.create_oval(i.position.x - 5, i.position.y - 5, i.position.x + 5, i.position.y + 5, fill='blue')
        p = i.position.sum(i.velocity)
        can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last")

    for i in wdata.wanted_list:
        can.create_oval(i.position.x - 7, i.position.y - 7, i.position.x + 7, i.position.y + 7, fill='blue')
        p = i.position.sum(i.velocity)
        can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last")

    for i in wdata.transports:
        if i.is_alive:
            can.create_polygon(i.position.x - wdata.transport_radius, i.position.y,
                               i.position.x, i.position.y - wdata.transport_radius,
                               i.position.x + wdata.transport_radius, i.position.y,
                               i.position.x, i.position.y + wdata.transport_radius,
                               fill="green")


    can.pack()

    root.mainloop()