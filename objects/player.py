from objects.gameobject import GameObject
from math2d.vec2 import Vec2
from world.scene import Scene
import glfw

class Player(GameObject):
    def __init__(self, name: str, scene: Scene, color: tuple = (1, 1, 1), speed: float = 5, texture = None, jump_force: float = 10):
        super().__init__(name, color, texture)
        self.speed = speed
        self.jump_force = jump_force
        self.scene = scene
        self.is_grounded = False
        self.initialized = False
        self.reset_pos = Vec2(0, 0)

    def update(self, window):
        if not self.initialized:
            self.reset_pos = self.transform.position
            self.initialized = True
        self.move(window)
        self.jump(window)

    def move(self, window):
        dx = 0
        dy = 0
        if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS: dy = -self.speed
        if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS: dy = self.speed
        if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS: 
            dx = -self.speed
            self.sprite_renderer.flip_x = True
        if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS: 
            dx = self.speed
            self.sprite_renderer.flip_x = False
        if glfw.get_key(window, glfw.KEY_R) == glfw.PRESS: # ! ТІЛЬКИ ДЛЯ ТЕСТУ
            self.die()
        self.transform.translate(Vec2(dx, dy))

    def jump(self, window):
        if glfw.get_key(window, glfw.KEY_SPACE) == glfw.PRESS and self.is_grounded: 
            self.rigidbody.velocity.y -= self.jump_force

    def die(self):
        self.transform.set_position(self.reset_pos)