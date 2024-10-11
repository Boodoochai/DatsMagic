from DatsMagic.DatsMagic.datsmagic import WorldData
from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2


def slow_down_ships(world_data: WorldData, delta_time):
    for ship in world_data.transports:
        ship.acceleration = Vec2(-ship.velocity.x / delta_time, -ship.velocity.y / delta_time)


def apply_anomaly_gravity(world_data: WorldData, gravity_strength=1.0):
    for ship in world_data.transports:
        closest_anomaly = None
        min_distance = float('inf')

        for anomaly in world_data.anomalies:
            distance = ship.position.distance_to(anomaly.position)
            if distance < min_distance:
                min_distance = distance
                closest_anomaly = anomaly

        if closest_anomaly is not None:
            direction = closest_anomaly.position.copy()
            direction.subtract(ship.position)
            direction.normalize()

            direction.multiply(world_data.max_accel)

            ship.acceleration = direction