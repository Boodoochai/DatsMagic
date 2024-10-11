from DatsMagic.DatsMagic.datsmagic import WorldData, Ship
from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2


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

