from gameobject import GameObject
from vec2 import Vec2
from scene import Scene
import glfw

class Player(GameObject):
    def __init__(self, name: str, scene: Scene, color: tuple = (1, 1, 1), speed: float = 5, texture = None):
        super().__init__(name, color, texture)
        self.speed = speed
        self.scene = scene

    def update(self, window):
        self.move(window)

    def move(self, window):
        dx = 0
        dy = 0
        if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS: dy = -self.speed
        if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS: dy = self.speed
        if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS: dx = -self.speed
        if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS: dx = self.speed
        self.transform.translate(Vec2(dx, dy))