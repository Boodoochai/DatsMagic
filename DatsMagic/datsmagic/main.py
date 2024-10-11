import logging
from datsmagic.Engine import Engine
from datsmagic.ServerHandler import ServerHandler
from datsmagic.Logger import Logger


def main():
    print("App started.")

    logger = Logger()

    logger.system.info("App started.")

    server_handler = ServerHandler(logger)

    logger.system.info("Server handler initialized.")

    engine = Engine(server_handler, logger)

    logger.system.info("Engine initialized.")
    logger.system.info("Staring engine.")

    engine.start()
    logger.system.info("Engine stopped.")
    logger.system.info("Program finished.")


if __name__ == "__main__":
    main()
