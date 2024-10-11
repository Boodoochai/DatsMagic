from DatsMagic.DatsMagic.datsmagic import WorldData
from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2


def slow_down_ships(world_data: WorldData, delta_time):
    for ship in world_data.transports:
        ship.acceleration = Vec2(-ship.velocity.x / delta_time, -ship.velocity.y / delta_time)
        ship.update_velocity(delta_time)

def get_ships_closer