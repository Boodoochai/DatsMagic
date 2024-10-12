import math


class Vec2:
    def __init__(self, x=0.0, y=0.0) -> None:
        self.x = x
        self.y = y

    def copy(self):
        return Vec2(self.x, self.y)

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def normalize(self):
        magnitude = math.sqrt(self.x ** 2 + self.y ** 2)
        if magnitude > 0:
            self.x /= magnitude
            self.y /= magnitude

    def subtract(self, other):
        self.x -= other.x
        self.y -= other.y

    def add(self, other):
        self.x += other.x
        self.y += other.y

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def cross(self, other):
        return self.x * other.y - self.y * other.x

    def sum(self, other):
        return Vec2(self.x + other.x, self.y + other.y)

    def diff(self, other):
        return Vec2(self.x - other.x, self.y - other.y)

    def mul(self, scalar):
        return Vec2(self.x * scalar, self.y * scalar)

    def magnitude(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def rotate90(self):
        return Vec2(-self.y, self.x)
    def rotate_angle(self, angle: float):
        return self.mul(math.cos(angle)).sum(self.rotate90().mul(math.sin(angle)))

    def multiply(self, scalar):
        self.x *= scalar
        self.y *= scalar

    def __repr__(self):
        return f"({self.x:.7f}, {self.y:.7f})"
