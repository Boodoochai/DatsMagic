from datsmagic.Vec2 import Vec2

class Anomali:
    def __init__(self) -> None:
        self.effective_radius : float = 0
        self.id : str = ""
        self.radius : int = 0
        self.strength : int = 0
        self.velocity : Vec2 = Vec2()
        self.position : Vec2 = Vec2()
    