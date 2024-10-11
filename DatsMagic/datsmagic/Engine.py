'''
Управляет все приложением.
'''


class Engine:
    def __init__(self, server_handler_arg, logger) -> None:
        self.server_handler = server_handler_arg
        self.logger = logger

    def start(self):
        move_num = 0
        while True:
            move_num += 1
            self.logger.system.info(f"Starting move number {move_num}.")
            self.run()

    def run(self):
        pass
