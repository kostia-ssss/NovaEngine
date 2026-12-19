from math2d.vec2 import Vec2
from components.transform import Transform

class Rigidbody:
    def __init__(self):
        self.velocity = Vec2(0, 0)
        self.acceleration = Vec2(0, 0)
        self.use_gravity = True
        self.mass = 1

    def update_velocity(self):
        self.velocity += self.acceleration

    def clear_acceleration(self):
        self.acceleration = Vec2(0, 0)

    def update_position(self, transform: Transform):
        transform.position += self.velocity

    def add_force(self, force: Vec2):
        self.acceleration += force