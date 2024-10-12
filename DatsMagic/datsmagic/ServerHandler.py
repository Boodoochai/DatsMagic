from datsmagic.WorldData import WorldData
import requests
from datsmagic.Logger import Logger

from datsmagic.Anomali import Anomali
from datsmagic.Enemy import Enemy
from datsmagic.Money import Money
from datsmagic.Ship import Ship
import time

'''
Будет делать запросы к серверу и обрабатывать ответы.
'''


class ServerHandler:
    server_url = "https://games.datsteam.dev/"
    test_server_url = "https://games-test.datsteam.dev/"
    local_test_server_url = "http://127.0.0.1:8000/"
    token = "670379f994851670379f994853"
    token_header_parametr_name = "X-Auth-Token"

    def __init__(self, logger) -> None:
        self.logger: Logger = logger

    def request(self, request_data):
<<<<<<< HEAD
        server_url = self.server_url
=======
        Server_url = self.test_server_url
>>>>>>> origin/HEAD
        self.logger.system.info("Doing player request.")
        head = {self.token_header_parametr_name: self.token}
        response = requests.get(url=Server_url +
                                 "play/magcarp/player/move", json=request_data, headers=head)
        self.logger.system.info("Player request Done.")

        resp = dict(response.json())
        if response.status_code != 200:
            self.logger.system.error(
                f"Response code {response.status_code}. Message: {resp['error']}\nRequest data: {request_data}")

        return resp

    def make_request_data(self, world_data: WorldData):
        req_data = {"transports": []}
        for i in range(len(world_data.transports)):
            cur_ship = world_data.transports[i]

            E = 1e-6

            if cur_ship.acceleration.magnitude() > world_data.max_accel - E:
                cur_ship.acceleration.normalize()
                cur_ship.acceleration.multiply(world_data.max_accel - E)

            req_data['transports'].append(dict())
            req_data['transports'][-1]['acceleration'] = {
                'x': cur_ship.acceleration.x, 'y': cur_ship.acceleration.y}
            req_data['transports'][-1]['activateShield'] = cur_ship.activate_shield
            req_data['transports'][-1]['attack'] = {'x': int(cur_ship.to_atack.x),
                                                    'y': int(cur_ship.to_atack.y)}
            req_data['transports'][-1]['id'] = cur_ship.id
        print(world_data.transports)
        print(req_data)
        return req_data

    def update_world_data(self, resp_data: dict, world_data: WorldData):
        # Обновление данных аномалий
        world_data.anomalies.clear()  # Очищаем текущий список аномалий перед обновлением
        for anomaly_resp in resp_data.get('anomalies', []):
            anomaly = Anomali()

            anomaly.effective_radius = anomaly_resp.get('effectiveRadius', 0)
            anomaly.id = anomaly_resp.get('id', '')
            anomaly.radius = anomaly_resp.get('radius', 0)
            anomaly.strength = anomaly_resp.get('strength', 0)

            # Обновляем вектор скорости аномалии
            anomaly.velocity.x = anomaly_resp['velocity'].get('x', 0)
            anomaly.velocity.y = anomaly_resp['velocity'].get('y', 0)

            # Позиция аномалии
            anomaly.position.x = anomaly_resp.get('x', 0)
            anomaly.position.y = anomaly_resp.get('y', 0)

            world_data.anomalies.append(anomaly)

        # Обновление данных атаки
        world_data.attack_cooldown_ms = resp_data.get('attackCooldownMs', 0)
        world_data.attack_damage = resp_data.get('attackDamage', 0)
        world_data.attack_explosion_radius = resp_data.get(
            'attackExplosionRadius', 0)
        world_data.attack_range = resp_data.get('attackRange', 0)

        # Обновление списка наград (bounties)
        world_data.bounties.clear()  # Очищаем текущий список наград перед обновлением
        for bounty_resp in resp_data.get('bounties', []):
            bounty = Money()

            bounty.points = bounty_resp.get('points', 0)
            bounty.radius = bounty_resp.get('radius', 0)
            bounty.x = bounty_resp.get('x', 0)
            bounty.y = bounty_resp.get('y', 0)

            world_data.bounties.append(bounty)

        # Обновление списка врагов (enemies)
        world_data.enemies.clear()  # Очищаем текущий список врагов перед обновлением
        for enemy_resp in resp_data.get('enemies', []):
            enemy = Enemy()

            enemy.health = enemy_resp.get('health', 0)
            enemy.kill_bounty = enemy_resp.get('killBounty', 0)
            enemy.shield_left_ms = enemy_resp.get('shieldLeftMs', 0)
            enemy.status = (enemy_resp.get('status', 'dead') == 'alive')

            # Обновляем вектор скорости врага
            enemy.velocity.x = enemy_resp['velocity'].get('x', 0)
            enemy.velocity.y = enemy_resp['velocity'].get('y', 0)

            # Позиция врага
            enemy.position.x = enemy_resp.get('x', 0)
            enemy.position.y = enemy_resp.get('y', 0)

            world_data.enemies.append(enemy)

        # Обновление размеров карты
        world_data.map_size.x = resp_data.get('mapSize', {}).get('x', 0)
        world_data.map_size.y = resp_data.get('mapSize', {}).get('y', 0)

        world_data.max_accel = resp_data.get('maxAccel', 0)
        world_data.max_speed = resp_data.get('maxSpeed', 0)
        world_data.name = resp_data.get('name', "")
        world_data.points = resp_data.get('points', 0)
        world_data.revive_timeout_sec = resp_data.get('reviveTimeoutSec', 0)
        world_data.shield_cooldown_ms = resp_data.get('shieldCooldownMs', 0)
        world_data.shield_time_ms = resp_data.get('shieldTimeMs', 0)
        world_data.transport_radius = resp_data.get('transportRadius', 0)

        world_data.transports.clear()  # Очищаем текущий список транспортов перед обновлением
        for transport_resp in resp_data.get('transports', []):
            ship = Ship()

            ship.anomaly_acceleration.x = transport_resp.get(
                'anomalyAcceleration', {}).get('x', 0)
            ship.anomaly_acceleration.y = transport_resp.get(
                'anomalyAcceleration', {}).get('y', 0)

            ship.atack_cooldown_ms = transport_resp.get('attackCooldownMs', 0)
            ship.death_count = transport_resp.get('deathCount', 0)
            ship.health = transport_resp.get('health', 0)
            ship.id = transport_resp.get('id', "")

            ship.self_acceleration.x = transport_resp.get(
                'selfAcceleration', {}).get('x', 0)
            ship.self_acceleration.y = transport_resp.get(
                'selfAcceleration', {}).get('y', 0)

            ship.shield_cooldown_ms = transport_resp.get('shieldCooldownMs', 0)
            ship.shield_left_ms = transport_resp.get('shieldLeftMs', 0)

            ship.is_alive = (transport_resp.get('status', 'dead') == 'alive')

            ship.velocity.x = transport_resp.get('velocity', {}).get('x', 0)
            ship.velocity.y = transport_resp.get('velocity', {}).get('y', 0)

            ship.position.x = transport_resp.get('x', 0)
            ship.position.y = transport_resp.get('y', 0)

            world_data.transports.append(ship)

        # Очищаем текущий список wanted_list перед обновлением
        world_data.wanted_list.clear()
        for enemy_resp in resp_data.get('wantedList', []):
            enemy = Enemy()

            enemy.health = enemy_resp.get('health', 0)
            enemy.kill_bounty = enemy_resp.get('killBounty', 0)
            enemy.shield_left_ms = enemy_resp.get('shieldLeftMs', 0)
            enemy.status = (enemy_resp.get('status', 'dead') == 'alive')

            # Обновляем вектор скорости врага
            enemy.velocity.x = enemy_resp.get('velocity', {}).get('x', 0)
            enemy.velocity.y = enemy_resp.get('velocity', {}).get('y', 0)

            # Обновляем позицию врага
            enemy.position.x = enemy_resp.get('x', 0)
            enemy.position.y = enemy_resp.get('y', 0)

            world_data.wanted_list.append(enemy)

    def request_outer(self, world_data):
        self.logger.main_timeline.info(f"Start forming request data.")
        start_time = int(round(time.time() * 1000))
        req_data = self.make_request_data(world_data)
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
            f"End forming request data. Time spend: {end_time - start_time}ms.")

        self.logger.main_timeline.info(f"Start making request.")
        start_time = int(round(time.time() * 1000))
        resp_data = self.request(req_data)
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
            f"End making request. Time spend: {end_time - start_time}ms.")

        self.logger.main_timeline.info(f"Start updating world data.")
        start_time = int(round(time.time() * 1000))
        self.update_world_data(resp_data, world_data)
        end_time = int(round(time.time() * 1000))
        self.logger.main_timeline.info(
            f"End updating world data. Time spend: {end_time - start_time}ms.")
