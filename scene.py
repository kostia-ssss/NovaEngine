from gameobject import GameObject
from renderer import Renderer
from physics import PhysicsWorld
from collision import CollisionWorld

class Scene:
    def __init__(self):
        self.objects = []
        self.physics = PhysicsWorld()
        self.collision = CollisionWorld()

    def add_object(self, object: GameObject):
        self.objects.append(object)
        self.physics.add_body(object)
        self.collision.add_object(object)

    def remove_object(self, object: GameObject):
        self.objects.remove(object)

    def clear(self):
        self.objects.clear()

    def render_objects(self, renderer: Renderer):
        for o in self.objects:
            renderer.draw_object(o)

    def update_objects(self, window):
        for o in self.objects:
            o.update(window)
        self.physics.update()
        self.collision.update_colliders()