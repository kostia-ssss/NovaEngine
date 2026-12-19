from transform import Transform
from rigidbody import Rigidbody
from collider import Collider

class GameObject:
    def __init__(self, name: str, color: tuple = (1.0, 1.0, 1.0), texture = None):
        self.name = name
        self.transform = Transform()
        self.rigidbody = Rigidbody()
        self.collider = Collider()
        self.visible = True
        self.active = True
        self.color = color
        self.texture = texture

    def update(self, window):
        pass