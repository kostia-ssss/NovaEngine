from components.transform import Transform
from components.rigidbody import Rigidbody
from physics.collider import Collider
from components.sprite_renderer import SpriteRenderer

class GameObject:
    def __init__(self, name: str, color: tuple = (1.0, 1.0, 1.0), texture = None):
        self.name = name
        self.transform = Transform()
        self.rigidbody = Rigidbody()
        self.collider = Collider()
        self.sprite_renderer = SpriteRenderer(color, texture)
        self.visible = True
        self.active = True

    def update(self, window):
        pass