from datsmagic.WorldData import WorldData
from datsmagic.Vec2 import Vec2
import pygame


class Visualizer:
    def __init__(self, world_data: WorldData) -> None:
        self.screen_size = Vec2(1300, 1300)
        self.screen = pygame.display.set_mode(
            (self.screen_size.x, self.screen_size.y))
        self.world_data = world_data

    def translate_coordinates(self, coords: Vec2) -> Vec2:
        coords = Vec2(coords.x, coords.y)
        return Vec2(coords.x / (self.world_data.map_size.x) * self.screen_size.x,
                    coords.y / (self.world_data.map_size.y) * self.screen_size.y)

    def translate_radius(self, rad):
        return rad / self.world_data.map_size.x * self.screen_size.x

    def draw_elipse(self, p1: Vec2, p2: Vec2, color):
        p1 = self.translate_coordinates(p1)
        p2 = self.translate_coordinates(p2)
        pygame.draw.ellipse(self.screen, color, (p1.x, p1.y, p2.x, p2.y))

    def draw_circle(self, p1, r, color):
        p1 = self.translate_coordinates(p1)
        pygame.draw.circle(self.screen, color, (p1.x, p1.y), r)

    def draw(self):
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

        self.screen.fill(background_color)

        for i in self.world_data.anomalies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1, self.translate_radius(
                i.effective_radius), color_anomalies_inner)

        for i in self.world_data.anomalies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1,  self.translate_radius(
                i.radius), color_anomalies_outer)

        for i in self.world_data.bounties:
            p1 = Vec2(i.x, i.y)
            self.draw_circle(p1, i.radius, color_money)

        for i in self.world_data.enemies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(
                p1, self.world_data.transport_radius, color_enemies)

        for i in self.world_data.wanted_list:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1, 7, color_wanted_enemy)

        for i in self.world_data.transports:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(
                p1, self.world_data.transport_radius, color_transports)

        pygame.display.update()

        # for i in self.world_data.anomalies:
        #     p1 = Vec2(i.position.x - i.effective_radius,
        #               i.position.y - i.effective_radius)
        #     p2 = Vec2(i.position.x + i.effective_radius,
        #               i.position.y + i.effective_radius)
        #     self.draw_elipse(p1, p2, color_anomalies_inner)

        #     p1 = Vec2(i.position.x - i.radius, i.position.y - i.radius)
        #     p2 = Vec2(i.position.x + i.radius, i.position.y + i.radius)
        #     self.draw_elipse(p1, p2, color_anomalies_outer)

        # for i in self.world_data.bounties:
        #     p1 = Vec2(i.x - i.radius, i.y - i.radius)
        #     p2 = Vec2(i.x + i.radius, i.y + i.radius)
        #     self.draw_elipse(p1, p2, color_money)

        # for i in self.world_data.enemies:
        #     p1 = Vec2(i.position.x - 5, i.position.y - 5)
        #     p2 = Vec2(i.position.x + 5, i.position.y + 5)
        #     self.draw_elipse(p1, p2, color_enemies)

        # for i in self.world_data.wanted_list:
        #     p1 = Vec2(i.position.x - 7, i.position.y - 7)
        #     p2 = Vec2(i.position.x + 7, i.position.y + 7)
        #     self.draw_elipse(p1, p2, color_wanted_enemy)

        # for i in self.world_data.transports:
        #     p1 = Vec2(i.position.x - self.world_data.transport_radius,
        #               i.position.y - self.world_data.transport_radius)
        #     p2 = Vec2(i.position.x + self.world_data.transport_radius,
        #               i.position.y + self.world_data.transport_radius)
        #     self.draw_elipse(p1, p2, color_transports)

        # pygame.display.update()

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
