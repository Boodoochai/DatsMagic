from datsmagic.Vec2 import Vec2

class Ship:
    def __init__(self) -> None:
        self.acceleration : Vec2 = Vec2()
        self.to_atack : Vec2 = Vec2()
        self.activate_shield : bool = False
        self.position : Vec2 = Vec2()
        self.id : str = ""
        self.anomaly_acceleration : Vec2 = Vec2()
        self.atack_cooldown_ms : int = 0
        self.death_count : int  = 0
        self.health : int = 0
        self.self_acceleration : Vec2 = Vec2()
        self.shield_cooldown_ms : int = 0
        self.shield_left_ms : int = 0
        self.is_alive : bool = True
        self.velocity : Vec2 = Vec2()