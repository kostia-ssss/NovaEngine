from transform import Transform
from vec2 import Vec2

class GameObject:
    def __init__(self, name: str, color: tuple = (1.0, 1.0, 1.0)):
        self.name = name
        self.transform = Transform()
        self.visible = True
        self.active = True
        self.color = color

    def update(self, window):
        pass