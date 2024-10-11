import logging


class Logger:
    def __init__(self) -> None:
        self.system = logging.getLogger("system")
        self.game = logging.getLogger("game")
        self.jsons = logging.getLogger("jsons")

        logging.basicConfig(level=logging.INFO)

        py_formatter = logging.Formatter(
            "%(asctime)s %(levelname)s %(message)s")

        system_handler = logging.FileHandler("system.log", mode='w')
        system_handler.setFormatter(py_formatter)
        self.system.addHandler(system_handler)

        game_handler = logging.FileHandler("game.log", mode="w")
        game_handler.setFormatter(py_formatter)
        self.game.addHandler(game_handler)

        jsons_handler = logging.FileHandler("sample.log", mode="w")
        self.jsons.addHandler(jsons_handler)
