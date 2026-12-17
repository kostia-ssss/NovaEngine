from gameobject import GameObject
from renderer import Renderer

class Scene:
    def __init__(self):
        self.objects = []

    def add_object(self, object: GameObject):
        self.objects.append(object)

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