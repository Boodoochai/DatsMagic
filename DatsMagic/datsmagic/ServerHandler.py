from datsmagic.WorldData import WorldData
import requests
from datsmagic.Logger import Logger

'''
Будет делать запросы к серверу и обрабатывать ответы.
'''


class ServerHandler:
    server_url = "https://games.datsteam.dev/"
    test_server_url = "https://games-test.datsteam.dev/"
    token = "670379f994851670379f994853"
    token_header_parametr_name = "X-Auth-Token"

    def __init__(self, logger) -> None:
        self.logger: Logger = logger

    def request(self, request_data):
        self.logger.system.info("Doing player request.")
        head = {self.token_header_parametr_name: self.token}
        response = requests.post(url=self.test_server_url +
                                 "play/magcarp/player/move", json=request_data, headers=head)
        self.logger.system.info("Player request Done.")

        resp = dict(response.json())
        if response.status_code != 200:
            self.logger.system.error(
                f"Response code {response.status_code}. Message: {resp['error']}\nRequest data: {request_data}")

        return resp

    def make_request_data(self, world_data: WorldData):
        req_data = {"transports" : []}
        for i in range(len(world_data.transports)):
            cur_ship = world_data.transports[i]
            req_data['transports'].append(dict())
            req_data['transports'][-1]['acceleration'] = {
                'x': cur_ship.acceleration.x, 'y': cur_ship.acceleration.y}
            req_data['transports'][-1]['activateShield'] = cur_ship.activate_shield
            req_data['transports'][-1]['attack'] = {'x': int(cur_ship.to_atack.x),
                                      'y': int(cur_ship.to_atack.y)}
            req_data['transports'][-1]['id'] = cur_ship.id
        return req_data

    def update_world_data(self, resp_data: dict, world_data: WorldData):
        world_data.attack_cooldown_ms = resp_data['attackCooldownMs']
        world_data.attack_damage = resp_data['attackDamage']
        # TODO
        pass

    def request_outer(self, world_data):
        req_data = self.make_request_data(world_data)
        resp_data = self.request(req_data)
        self.update_world_data(resp_data)
