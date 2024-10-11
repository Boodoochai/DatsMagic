import requests

'''
Будет делать запросы к серверу и обрабатывать ответы.
'''


class ServerHandler:
    server_url = "https://games.datsteam.dev/"
    test_server_url = "https://games-test.datsteam.dev/"
    token = "670379f994851670379f994853"
    token_header_parametr_name = "X-Auth-Token"

    def __init__(self, logger) -> None:
        self.logger = logger

    def request(self, request_data):
        self.logger.system.info("Doing player request.")
        headers = {self.token_header_parametr_name: self.token}
        response = requests.post(url=self.server_url +
                                 "play/magcarp/player/move", json=request_data, headers=headers)
        self.logger.system.info("Player request Done.")
        return response

    def make_request_data(self, world_data):
        pass

    def update_world_data(self, resp_data):
        pass

    def request_outer(self, world_data):
        req_data = self.make_request_data(world_data)
        resp_data = self.request(req_data)
        self.update_world_data(resp_data)
