import glfw
from OpenGL.GL import *
from objects.gameobject import GameObject
from render.renderer import Renderer
from math2d.vec2 import Vec2
from world.scene import Scene
from objects.player import Player
from render.texture import Texture
from objects.enemy import Enemy
from world.map import map
from render.camera import Camera

glfw.init()
window = glfw.create_window(800, 600, "Engine", None, None)
glfw.make_context_current(window)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
glOrtho(0, 800, 600, 0, -1, 1)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

def scroll_callback(window, xoffset, yoffset):
    if yoffset > 0:
        camera.set_zoom(camera.zoom + 0.1)
    elif yoffset < 0:
        camera.set_zoom(camera.zoom - 0.1)

def setup_block():
    g.transform.set_position(Vec2(x*50, y*50))
    g.transform.scale = Vec2(block_size, block_size)
    g.rigidbody.use_gravity = False
    scene.add_static_object(g)

scene = Scene()

textures = {
    1: Texture("assets/grass_corner-0.png"),
    2: Texture("assets/grass_corner-90.png"),
    3: Texture("assets/grass_corner-180.png"),
    4: Texture("assets/grass_corner-270.png"),
    5: Texture("assets/grass-0.png"),
    6: Texture("assets/grass-90.png"),
    7: Texture("assets/grass-180.png"),
    8: Texture("assets/grass-270.png"),
    9: Texture("assets/ground.png")
}

block_size = 50
for y, row in enumerate(map):
    for x, item in enumerate(row):
        if item == 1:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 2:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 3:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 4:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 5:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 6:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 7:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 8:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        elif item == 9:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()
        

player = Player("Player", scene, (1, 1, 1), 5, Texture("assets/player.png"), 15)
player.transform.set_position(Vec2(3000, 200))
player.transform.scale = Vec2(30, 60)

enemy = Enemy("Enemy", (1, 1, 1), 3, 150, Texture("assets/mouse.png"))
enemy.transform.set_position(Vec2(3400, 300))
enemy.transform.scale = Vec2(50, 50)

camera = Camera(Vec2(400, 300))
renderer = Renderer(camera)

scene.add_dynamic_object(player)
scene.add_dynamic_object(enemy)

glfw.set_scroll_callback(window, scroll_callback)

while not glfw.window_should_close(window):
    glfw.poll_events()

    glClearColor(0.1, 0.0, 0.2, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

    scene.render_objects(renderer)
    scene.update_objects(window)
    camera.follow(player)

    

    glfw.swap_buffers(window)

glfw.terminate()