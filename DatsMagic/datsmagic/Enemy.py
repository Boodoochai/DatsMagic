from datsmagic.Vec2 import Vec2


class Enemy:
    def __init__(self) -> None:
        self.health = 0
        self.kill_bounty = 0
        self.shield_left_ms = 0
        self.status = False
        self.velocity = Vec2()
        self.position = Vec2()
