from math2d.vec2 import Vec2
from components.rigidbody import Rigidbody
from objects.gameobject import GameObject

class PhysicsWorld:
    def __init__(self):
        self.gravity = Vec2(0, 1)
        self.bodies = []

    def apply_gravity(self, rigidbody: Rigidbody):
        if rigidbody.use_gravity:
            rigidbody.acceleration += self.gravity

    def add_body(self, object: GameObject):
        self.bodies.append((object.rigidbody, object.transform))

    def update(self):
        for b in self.bodies:
            rb = b[0]
            transform = b[1]
            self.apply_gravity(rb)
            rb.update_velocity()
            rb.clear_acceleration()
            rb.update_position(transform)