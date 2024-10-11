from datsmagic import WorldData, Ship
from datsmagic.Vec2 import Vec2

from DatsMagic.DatsMagic.datsmagic.Geometry import point_to_segment_distance


def slow_down_ships(world_data: WorldData, delta_time):
    for ship in world_data.transports:
        ship.acceleration = Vec2(-ship.velocity.x / delta_time, -ship.velocity.y / delta_time)


def apply_anomaly_gravity_for_ship(world_data: WorldData, ship: Ship, braking_margin=10.0):
    closest_anomaly = None
    min_distance = float('inf')

    # Поиск ближайшей аномалии
    for anomaly in world_data.anomalies:
        distance = ship.position.distance_to(anomaly.position)
        if distance < min_distance:
            min_distance = distance
            closest_anomaly = anomaly

    if closest_anomaly is not None:
        # Вектор направления к аномалии
        direction = closest_anomaly.position.copy()
        len_to_anomaly = direction.distance_to(ship.position)

        direction.subtract(ship.position)
        direction.normalize()

        # Рассчитаем расстояние до границы аномалии
        len_to_anomaly -= closest_anomaly.effective_radius
        len_to_anomaly = max(0.0, len_to_anomaly)

        # Время до остановки
        velocity_magnitude = ship.velocity.magnitude()
        if velocity_magnitude > 0:
            t = len_to_anomaly / velocity_magnitude
        else:
            t = float('inf')

        # Проверка, нужно ли тормозить
        if world_data.max_accel * t * t / 2 + braking_margin >= len_to_anomaly:
            # Если корабль должен тормозить, противоположное ускорение
            ship.acceleration = Vec2(-ship.velocity.x, -ship.velocity.y)
            ship.acceleration.normalize()
            ship.acceleration.multiply(world_data.max_accel)
        else:
            # Иначе направляем ускорение к аномалии
            direction.multiply(world_data.max_accel)
            ship.acceleration = direction


def apply_anomaly_gravity(world_data: WorldData, braking_margin=10.0):
    for ship in world_data.transports:
        apply_anomaly_gravity_for_ship(world_data, ship, braking_margin)


def update_ship_acceleration_to_nearest_bounty(world_data: WorldData):
    for ship in world_data.transports:
        if not world_data.bounties:  # Если нет монеток, корабли не ускоряются
            continue

        # Найдем ближайшую монетку
        closest_bounty = None
        closest_distance = float('inf')
        for bounty in world_data.bounties:
            # Создаем вектор от корабля к монетке
            bounty_position = Vec2(bounty.x, bounty.y)
            distance = ship.position.distance_to(bounty_position)

            if distance < closest_distance:
                intersects_anomaly = False
                for anomaly in world_data.anomalies:
                    # Вычисляем расстояние от монетки к отрезку (корабль к монетке)
                    if point_to_segment_distance(bounty_position, ship.position, anomaly.position) < anomaly.radius:
                        intersects_anomaly = True
                        break

                if intersects_anomaly:
                    continue

                closest_distance = distance
                closest_bounty = bounty_position

        if closest_bounty:
            # Рассчитываем направление ускорения
            direction = closest_bounty.diff(ship.position)
            direction.normalize()

            # Устанавливаем новое ускорение корабля в направлении монеты
            ship.self_acceleration = direction.mul(world_data.max_accel)