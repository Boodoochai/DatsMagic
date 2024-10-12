from datsmagic.WorldData import WorldData
from datsmagic.Vec2 import Vec2
import pygame


class Visualizer:
    def __init__(self, world_data: WorldData) -> None:
        self.screen_size = Vec2(1300, 1300)
        self.add_screen = Vec2(1000, 1300)
        self.screen = pygame.display.set_mode(
            (self.screen_size.x + self.add_screen.x, self.screen_size.y))
        self.world_data = world_data

    def translate_coordinates(self, coords: Vec2, obl1, obl2) -> Vec2:
        coords = Vec2(coords.x, coords.y)
        obl1_size = Vec2(obl1[2] - obl1[0], obl1[3] - obl1[1])
        obl2_size = Vec2(obl2[2] - obl2[0], obl2[3] - obl2[1])
        return Vec2(coords.x / (obl2_size.x) * obl1_size.x + obl1[0],
                    coords.y / (obl2_size.y) * obl1_size.y + obl1[1])

    def translate_radius(self, rad, obl1, obl2):
        obl1_size = Vec2(obl1[2] - obl1[0], obl1[3] - obl1[1])
        obl2_size = Vec2(obl2[2] - obl2[0], obl2[3] - obl2[1])
        return rad / obl2_size.x * obl1_size.x

    def draw_elipse(self, p1: Vec2, p2: Vec2, color, obl1, obl2):
        p1 = self.translate_coordinates(p1, obl1, obl2)
        p2 = self.translate_coordinates(p2, obl1, obl2)

        # if (p2.x > obl1[2] or p1.x < obl1[0]):
        #     return
        pygame.draw.ellipse(self.screen, color, (p1.x, p1.y, p2.x, p2.y))

    def draw_circle(self, p1, r, color, obl1, obl2):
        center = Vec2((obl2[0]), (obl2[1]))
        p1 = Vec2(p1.x - center.x, p1.y - center.y)
        p1 = self.translate_coordinates(p1, obl1, obl2)
        # r = self.translate_radius(r, obl1, obl2)
        # if (p1.x + r > obl1[2] or p1.x - r < obl1[0]):
        #     return
        pygame.draw.circle(self.screen, color, (p1.x, p1.y), r)

    def draw_add_screen(self):
        pygame.draw.rect(self.screen, (50, 50, 50), (self.screen_size.x,
                         0, self.screen_size.x + self.add_screen.x, self.screen_size.y))

        if (len(self.world_data.transports) == 0):
            return
        v1 = self.world_data.transports[0].position
        min_screen_size = Vec2(800, 800)
        pygame.draw.rect(self.screen, (100, 100, 100), (self.screen_size.x + 100, 100,
                         self.screen_size.x + 100 + min_screen_size.x, min_screen_size.y + 100))
        self.draw_on_oblast((self.screen_size.x + 100, 100, self.screen_size.x + 100 + min_screen_size.x, min_screen_size.y + 100),
                            (v1.x - 1000, v1.y - 1000, v1.x + 1000, v1.y + 1000))
        # min_screen_size = Vec2(300, 300)
        # c = 0
        # for v in self.world_data.transports:
        #     v = v.position
        #     self.draw_on_oblast((self.screen_size.x + 100, 100 + c * (100 + min_screen_size.y), self.screen_size.x + 100 + min_screen_size.x, min_screen_size.y + 100 + c * (min_screen_size.y + 100)),
        #                         (v.x - 300, v.y - 300, v.x + 300, v.y + 300))
        #     c += 1

    def draw_on_oblast(self, obl1, obl2):
        WHITE = (255, 255, 255)
        BLUE = (0, 0, 255)
        RED = (255, 0, 0)
        GREEN = (0, 255, 0)
        color_anomalies_outer = (255, 255, 255)
        color_anomalies_inner = BLUE
        color_money = GREEN
        color_enemies = RED
        color_wanted_enemy = (255, 255, 0)
        color_transports = (0, 255, 255)
        for i in self.world_data.anomalies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1, self.translate_radius(
                i.effective_radius, obl1, obl2), color_anomalies_inner, obl1, obl2)

        for i in self.world_data.anomalies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1,  self.translate_radius(
                i.radius, obl1, obl2), color_anomalies_outer, obl1, obl2)

        for i in self.world_data.bounties:
            p1 = Vec2(i.x, i.y)
            self.draw_circle(p1, i.radius, color_money, obl1, obl2)

        for i in self.world_data.enemies:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(
                p1, self.world_data.transport_radius, color_enemies, obl1, obl2)

        for i in self.world_data.wanted_list:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(p1, 7, color_wanted_enemy, obl1, obl2)

        for i in self.world_data.transports:
            p1 = Vec2(i.position.x, i.position.y)
            self.draw_circle(
                p1, self.world_data.transport_radius, color_transports, obl1, obl2)

    def draw(self):
        background_color = (0, 0, 0)

        self.screen.fill(background_color)

        self.draw_add_screen()

        pygame.draw.rect(self.screen, (20, 20, 20), (0, 0, self.screen_size.x, self.screen_size.y))

        self.draw_on_oblast((0, 0, self.screen_size.x, self.screen_size.y),
                            (0, 0, self.world_data.map_size.x, self.world_data.map_size.y))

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
