from datsmagic.WorldData import WorldData
from datsmagic.Ship import Ship
'''
Управляет всем приложением.
'''


class Engine:
    def __init__(self, server_handler_arg, logger) -> None:
        self.server_handler = server_handler_arg
        self.logger = logger
        self.world_data = WorldData()

    def init_world_data(self):
        for i in range(5):
            self.world_data.transports.append(Ship())
            self.world_data.transports[-1].

    def start(self):
        self.init_world_data()
        move_num = 0
        while True:
            move_num += 1
            self.logger.system.info(f"Starting move number {move_num}.")
            self.run()

    def move_ships(self):
        pass

    def update_world_info(self):
        pass

    def run(self):
        self.move_ships()
        self.server_handler.request_outer(self.world_data)
