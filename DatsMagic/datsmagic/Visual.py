from datsmagic.WorldData import WorldData
import pygame
from datsmagic.Vec2 import Vec2


def translate_coordinates(coords: Vec2, sc_size: Vec2, map_size: Vec2) -> Vec2:
    return Vec2(coords.x / map_size.x * sc_size.x, coords.y / map_size.y * sc_size.y)


def draw_elipse(p1: Vec2, p2: Vec2, sc, color, sc_size, map_size):
    p1.x = translate_coordinates(p1.x, sc_size, map_size)
    p1.y = translate_coordinates(p1.y, sc_size, map_size)
    p2.x = translate_coordinates(p2.x, sc_size, map_size)
    p2.y = translate_coordinates(p2.y, sc_size, map_size)
    pygame.draw.ellipse(sc, color, (p1.x, p1.y, p2.x, p2.y))


def draw(wdata: WorldData, sc, sc_size: Vec2):
    WHITE = (255, 255, 255)
    BLUE = (0, 0, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)

    background_color = (0, 0, 0)
    color_anomalies_outer = (255, 255, 255)
    color_anomalies_inner = BLUE
    color_money = GREEN
    color_enemies = RED
    color_wanted_enemy = (255, 255, 0)
    color_transports = (0, 255, 255)

    sc.fill((0, 0, 0))

    colors = [WHITE, BLUE, RED, GREEN, WHITE, BLUE, RED, GREEN]

    for i in wdata.anomalies:
        p1 = Vec2(i.position.x - i.effective_radius,
                  i.position.y - i.effective_radius)
        p2 = Vec2(i.position.x + i.effective_radius,
                  i.position.y + i.effective_radius)
        draw_elipse(p1, p2, sc, color_anomalies_inner, sc_size, wdata.map_size)

        p1 = Vec2(i.position.x - i.radius, i.position.y - i.radius)
        p2 = Vec2(i.position.x + i.radius, i.position.y + i.radius)
        draw_elipse(p1, p2, sc, color_anomalies_outer, sc_size, wdata.map_size)

    for i in wdata.bounties:
        p1 = Vec2(i.x - i.radius, i.y - i.radius)
        p2 = Vec2(i.x + i.radius, i.y + i.radius)
        draw_elipse(p1, p2, sc, color_money, sc_size, wdata.map_size)

    for i in wdata.enemies:
        p1 = Vec2(i.position.x - 5, i.position.y - 5)
        p2 = Vec2(i.position.x + 5, i.position.y + 5)
        draw_elipse(p1, p2, sc, color_enemies, sc_size, wdata.map_size)

    for i in wdata.wanted_list:
        p1 = Vec2(i.position.x - 7, i.position.y - 7)
        p2 = Vec2(i.position.x + 7, i.position.y + 7)
        draw_elipse(p1, p2, sc, color_wanted_enemy, sc_size, wdata.map_size)

    for i in wdata.transports:
        p1 = Vec2(i.position.x - wdata.transport_radius,
                  i.position.y - wdata.transport_radius)
        p2 = Vec2(i.position.x + wdata.transport_radius,
                  i.position.y + wdata.transport_radius)
        draw_elipse(p1, p2, sc, color_transports, sc_size, wdata.map_size)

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
