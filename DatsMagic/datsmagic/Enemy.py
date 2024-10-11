from datsmagic.Vec2 import Vec2


class Enemy:
    def __init__(self) -> None:
        self.health : int = 0
        self.kill_bounty : int = 0
        self.shield_left_ms : int = 0
        self.status : bool = False
        self.velocity : Vec2 = Vec2()
        self.position : Vec2 = Vec2()
