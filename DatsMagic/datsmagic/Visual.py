from datsmagic.WorldData import WorldData
import pygame


def draw(wdata: WorldData, can):

    to_del = []

    # pygame.draw.ellipse(can, (255, 255, 255), (100, 100, 200, 200))

    for i in wdata.anomalies:
        pygame.draw.ellipse(can, (255, 255, 255), (i.position.x - i.effective_radius, i.position.y - i.effective_radius,
                            i.position.x + i.effective_radius, i.position.y + i.effective_radius))

    # for i in wdata.anomalies:
    #     to_del.append(can.create_oval(i.position.x - i.effective_radius, i.position.y - i.effective_radius,
    #                     i.position.x + i.effective_radius, i.position.y + i.effective_radius, fill="pink"))
    #     to_del.append(can.create_oval(i.position.x - i.radius, i.position.y - i.radius,
    #                     i.position.x + i.radius, i.position.y + i.radius, fill="red"))
    #     p = i.position.sum(i.velocity)
    #     to_del.append(can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last"))

    # for i in wdata.bounties:
    #     to_del.append(can.create_oval(i.x - i.radius, i.y - i.radius, i.x + i.radius, i.y + i.radius, fill="yellow"))

    # for i in wdata.enemies:
    #     to_del.append(can.create_oval(i.position.x - 5, i.position.y - 5, i.position.x + 5, i.position.y + 5, fill='blue'))
    #     p = i.position.sum(i.velocity)
    #     to_del.append(can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last"))

    # for i in wdata.wanted_list:
    #     to_del.append(can.create_oval(i.position.x - 7, i.position.y - 7, i.position.x + 7, i.position.y + 7, fill='blue'))
    #     p = i.position.sum(i.velocity)
    #     to_del.append(can.create_line(i.position.x, i.position.y, p.position.x, p.position.y, arrow="last"))

    # for i in wdata.transports:
    #     if i.is_alive:
    #         to_del.append(can.create_polygon(i.position.x - wdata.transport_radius, i.position.y,
    #                            i.position.x, i.position.y - wdata.transport_radius,
    #                            i.position.x + wdata.transport_radius, i.position.y,
    #                            i.position.x, i.position.y + wdata.transport_radius,
    #                            fill="green"))
    # can.update()
    # for i in to_del:
    #     can.delete(i)
