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
        orig = self.position
        follow_speed = 0.1
        pos = target.transform.position + target.transform.scale / 2
        direction = pos - self.position
        movement = direction * follow_speed
        self.position += movement

        if not self.check_bounds():
            self.position = orig

    def set_zoom(self, value: float):
        if value > 0.25 and value < 3:
            self.zoom = value

    def check_bounds(self):
        visible_size = self.viewport / self.zoom
        top_left = self.position - (visible_size / 2)

        if top_left.x >= 0 and top_left.y >= 0:
            return True
        else:
            return False