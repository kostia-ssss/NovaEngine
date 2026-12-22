from objects.gameobject import GameObject
from render.renderer import Renderer
from physics.physics import PhysicsWorld
from physics.collision import CollisionWorld
from render.camera import Camera

class Scene:
    def __init__(self):
        self.dyn_objects = []
        self.stat_objects = []
        self.physics = PhysicsWorld()
        self.collision = CollisionWorld()

    def add_static_object(self, object: GameObject):
        self.stat_objects.append(object)
        self.physics.add_body(object)
        self.collision.add_static_object(object)

    def add_dynamic_object(self, object: GameObject):
        self.dyn_objects.append(object)
        self.physics.add_body(object)
        self.collision.add_dynamic_object(object)

    def remove_object(self, object: GameObject):
        if object in self.dyn_objects:
            self.dyn_objects.remove(object)
        elif object in self.stat_objects:
            self.stat_objects.remove(object)

    def clear(self):
        self.dyn_objects.clear()
        self.stat_objects.clear()

    def render_objects(self, renderer: Renderer, camera: Camera):
        for o in self.stat_objects:
            if camera.is_visible(o):
                renderer.draw_object(o)

        for o in self.dyn_objects:
            if camera.is_visible(o):
                renderer.draw_object(o)

    def update_objects(self, window):
        for o in self.dyn_objects:
            o.update(window)

        self.physics.update()
        self.collision.update_colliders()