import glfw
from OpenGL.GL import *
from gameobject import GameObject
from renderer import Renderer
from vec2 import Vec2
from scene import Scene
from player import Player
from enemy import Enemy

glfw.init()
window = glfw.create_window(800, 600, "Engine", None, None)
glfw.make_context_current(window)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
glOrtho(0, 800, 600, 0, -1, 1)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

ground = GameObject("Ground", (0.5, 0.5, 0.5))
ground.transform.set_position(Vec2(0, 500))
ground.transform.scale = Vec2(800, 400)
ground.rigidbody.use_gravity = False

player = Player("Player", (1.0, 0.6, 0))
player.transform.set_position(Vec2(200, 200))
player.transform.scale = Vec2(50, 50)

enemy = Enemy("Enemy", (1.0, 0, 0))
enemy.transform.set_position(Vec2(400, 300))
enemy.transform.scale = Vec2(50, 50)

renderer = Renderer()
scene = Scene()
scene.add_object(player)
scene.add_object(ground)
scene.add_object(enemy)

while not glfw.window_should_close(window):
    glfw.poll_events()

    glClearColor(0.1, 0.1, 0.2, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

    scene.render_objects(renderer)
    scene.update_objects(window)

    glfw.swap_buffers(window)

glfw.terminate()