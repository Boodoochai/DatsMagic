from datsmagic.WorldData import WorldData
from datsmagic.Ship import Ship

def activate_shield(ship : Ship, worlddata : WorldData) -> None:
    flag : bool = False
    for i in worlddata.enemies:
        if ship.position.distance_to(i.position) < 200 and i.health >= ship.health:
            flag = True
            break
    if flag and ship.shield_cooldown_ms == 0:
        ship.activate_shield = True


def activate_shields(worlddata : WorldData) -> None:
    for i in worlddata.transports:
        activate_shield(i, worlddata)