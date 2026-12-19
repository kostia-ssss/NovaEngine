import math

class Vec2():
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other: Vec2):
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vec2):
        return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float):
        return Vec2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar: float):
        return Vec2(self.x / scalar, self.y / scalar)

    def length(self):
        return math.sqrt(self.x**2 + self.y**2)

    def normalized(self):
        if self.length() != 0:
            return self / self.length()
        else:
            return Vec2(0, 0)

    def __str__(self):
        return f"X: {self.x} Y: {self.y}"