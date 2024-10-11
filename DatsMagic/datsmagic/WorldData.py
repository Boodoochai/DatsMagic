from datsmagic.Vec2 import Vec2
from datsmagic.Anomali import Anomali
from datsmagic.Enemy import Enemy
from datsmagic.Money import Money
from datsmagic.Ship import Ship

class WorldData:
    def __init__(self) -> None:
        self.anomalies : list[Anomali] = []
        self.attack_cooldown_ms : int = 0
        self.attack_damage : int = 0
        self.attack_explosion_radius : int = 0
        self.attack_range : int = 0
        self.bounties : list[Money] = []
        self.enemies :list[Enemy] = []
        self.map_size : Vec2 = Vec2()
        self.max_accel : float= 0
        self.mex_speed : float = 0
        self.name : str = ""
        self.points : int = 0
        self.revive_timeout_sec : int = 0
        self.shield_cooldown_ms : int = 0
        self.transport_radius : int = 0
        self.transports : list[Ship] = []
        self.wanted_list : list[Enemy] = []
