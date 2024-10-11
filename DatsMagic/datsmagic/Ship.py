from datsmagic.Vec2 import Vec2

class Ship:
    def __init__(self) -> None:
        self.acceleration = Vec2()
        self.to_atack = Vec2()
        self.activate_shield = False
        self.position = Vec2()
        self.id = ""
        self.anomaly_acceleration = Vec2()
        self.atack_cooldown_ms = 0
        self.death_count = 0
        self.health = 0
        self.self_acceleration = Vec2()
        self.shield_cooldown_ms = 0
        self.shield_left_ms = 0
        self.is_alive = True
        self.velocity = Vec2()
    
    def parse(self, world_data):
        pass