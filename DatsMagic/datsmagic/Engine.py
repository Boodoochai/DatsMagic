from datsmagic import Tactics, Visual, ShoutTactic
from datsmagic.Logger import Logger
from datsmagic.Shield import activate_shields
from datsmagic.WorldData import WorldData
from datsmagic.Ship import Ship
#import pygame
from datsmagic.Vec2 import Vec2
from datsmagic.Visual import Visualizer
import time
'''
Управляет всем приложением.
'''


class Engine:
    def __init__(self, server_handler_arg, logger) -> None:
        self.server_handler = server_handler_arg
        self.logger: Logger = logger
        self.world_data = WorldData()
        self.visualizer = Visualizer(self.world_data)

    def init_world_data(self):
        self.server_handler.request_outer(self.world_data)

    def start(self):
        self.logger.system.info("Initalizing world data.")
        self.init_world_data()
        move_num = 0

        while True:
            move_num += 1
            self.logger.main_timeline.info(f"Starting move number {move_num}.")
            start_time = int(round(time.time() * 1000))
            self.do_move()
            end_time = int(round(time.time() * 1000))
            self.logger.main_timeline.info(f"Done move number {move_num}. Time spend: {end_time - start_time}ms.")

    def move_ships(self):
        Tactics.complex_money_tactic(self.world_data)
        ShoutTactic.find_best_target_for_ships(self.world_data)
        activate_shields(self.world_data)


    def do_move(self):
        # Moving ships
        self.logger.main_timeline.info(f"Start moving ships.")
        start_time = int(round(time.time() * 1000))
        self.move_ships()
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
            f"End moving ships. Time spend: {end_time - start_time}ms.")

        # Do server request
        self.logger.main_timeline.info(f"Start handle request.")
        start_time = int(round(time.time() * 1000))
        self.server_handler.request_outer(self.world_data)
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
            f"End handle request. Time spend: {end_time - start_time}ms.")

        # Draw map
        self.logger.main_timeline.info(f"Start drawing.")
        start_time = int(round(time.time() * 1000))
        self.visualizer.draw()
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
           f"End drawing. Time spend: {end_time - start_time}ms.")
