import logging
from datsmagic.Engine import Engine
from datsmagic.ServerHandler import ServerHandler

system_logger = logging.getLogger("system")
game_logger = logging.getLogger("game")


def setup_loggers():
    logging.basicConfig(level=logging.INFO)

    py_formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")

    system_handler = logging.FileHandler("system.log", mode='w')
    system_handler.setFormatter(py_formatter)
    system_logger.addHandler(system_handler)

    game_handler = logging.FileHandler("game.log", mode="w")
    game_handler.setFormatter(py_formatter)
    game_logger.addHandler(game_handler)


def main():
    print("App started.")
    setup_loggers()
    system_logger.info("App started.")

    server_handler = ServerHandler()

    system_logger.info("Server handler initialized.")

    engine = Engine(server_handler)

    system_logger.info("Engine initialized.")
    system_logger.info("Staring engine.")

    engine.start()
    
    system_logger.info("Engine stopped.")
    system_logger.info("Program finished.")


if __name__ == "__main__":
    main()
