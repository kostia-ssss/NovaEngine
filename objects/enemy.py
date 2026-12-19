from objects.gameobject import GameObject
from math2d.vec2 import Vec2

class Enemy(GameObject):
    def __init__(self, name: str, color: tuple = (1, 1, 1), speed: int = 3, length: int = 150, texture = None):
        super().__init__(name, color, texture)
        self.speed = speed
        self.length = length
        self.direction = 1
        self.initialized = False

    def update(self, window):
        if not self.initialized:
            self.start_x = self.transform.position.x
            self.initialized = True
        self.transform.translate(Vec2(self.speed * self.direction, 0))
        if self.transform.position.x >= self.start_x + self.length:
            self.direction = -1
            self.sprite_renderer.flip_x = True
        if self.transform.position.x < self.start_x:
            self.direction = 1
            self.sprite_renderer.flip_x = False