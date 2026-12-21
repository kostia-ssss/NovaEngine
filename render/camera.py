from math2d.vec2 import Vec2
from objects.gameobject import GameObject

class Camera:
    def __init__(self, position: Vec2 = None, zoom: float = None, viewport: Vec2 = None):
        if position is None: position = Vec2(0, 0)
        if zoom is None: zoom = 1
        if viewport is None: viewport = Vec2(800, 600)
        self.position = position
        self.zoom = zoom
        self.viewport = viewport

    def world_to_screen(self, world_position: Vec2):
        return (world_position - self.position) * self.zoom + (self.viewport / 2)

    def screen_to_world(self, screen_position: Vec2):
        return (screen_position - (self.viewport / 2)) / self.zoom + self.position

    def follow(self, target: GameObject):
        follow_speed = 0.1
        pos = target.transform.position + target.transform.scale / 2
        self.position = self.position + (pos - self.position) * follow_speed
        self.clamp()

    def clamp(self):
        half = self.viewport / self.zoom / 2
        self.position.x = max(self.position.x, half.x)
        self.position.y = max(self.position.y, half.y)

    def set_zoom(self, value: float):
        if 0.25 < value < 3:
            self.zoom = value
            self.clamp()