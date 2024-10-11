from datsmagic.Vec2 import Vec2
from datsmagic.Anomali import Anomali
from datsmagic.Enemy import Enemy
from datsmagic.Money import Money
from datsmagic.Ship import Ship

class WorldData:
    def __init__(self) -> None:
        self.anomalies : list[Anomali] = []
        self.attack_cooldown_ms = 0
        self.attack_damage = 0
        self.attack_explosion_radius = 0
        self.attack_range = 0
        self.bounties : list[Money] = []
        self.enemies :list[Enemy] = []
        self.map_size = Vec2()
        self.max_accel = 0
        self.mex_speed = 0
        self.name = ""
        self.points = 0
        self.revive_timeout_sec = 0
        self.shield_cooldown_ms = 0
        self.transport_radius = 0
        self.transports : list[Ship] = []
        self.wanted_list : list[Enemy] = []
