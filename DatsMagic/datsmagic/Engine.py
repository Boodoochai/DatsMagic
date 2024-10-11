from datsmagic import Tactics, Visual
from datsmagic.Logger import Logger
from datsmagic.WorldData import WorldData
from datsmagic.Ship import Ship
import pygame
from datsmagic.Vec2 import Vec2

'''
Управляет всем приложением.
'''


class Engine:
    def __init__(self, server_handler_arg, logger) -> None:
        self.server_handler = server_handler_arg
        self.logger: Logger = logger
        self.world_data = WorldData()

    def init_world_data(self):
        self.server_handler.request_outer(self.world_data)

    def start(self):
        self.logger.system.info("Initalizing world data.")
        self.init_world_data()
        move_num = 0
        self.screen_size = Vec2(1300, 1300)
        self.sc = pygame.display.set_mode((self.screen_size.x, self.screen_size.y))

        while True:
            move_num += 1
            self.logger.system.info(f"Starting move number {move_num}.")
            self.do_move()
            pygame.display.update()
            self.sc.fill((0, 0, 0))

    def move_ships(self):
        Tactics.update_ship_acceleration_to_nearest_bounty(self.world_data)

    def do_move(self):
        self.move_ships()
        self.server_handler.request_outer(self.world_data)
        Visual.draw(self.world_data, self.sc, self.screen_size)
