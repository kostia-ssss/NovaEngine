import glfw
from OpenGL.GL import *
from objects.gameobject import GameObject
from objects.player import Player
from objects.killobject import KillObject
from objects.enemy import Enemy
from world.map import map
from world.enemies_map import enemies_map
from world.scene import Scene
from render.camera import Camera
from render.texture import Texture
from render.renderer import Renderer
from math2d.vec2 import Vec2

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
        if item != 0:
            g = GameObject("Ground", (1, 1, 1), textures[item])
            setup_block()

for y, row in enumerate(enemies_map):
    for x, item in enumerate(row):
        if item != 0:
            e = Enemy("Enemy", (1, 1, 1), 3, item*150, Texture("assets/mouse.png"))
            e.transform.set_position(Vec2(x*50, y*50))
            e.transform.scale = Vec2(block_size, block_size)
            scene.add_dynamic_object(e)

player = Player("Player", scene, (1, 1, 1), 5, Texture("assets/player.png"), 15)
player.transform.set_position(Vec2(3500, 300))
player.transform.scale = Vec2(30, 60)

# kill_zone = KillObject("KillZone", (1, 0, 0))
# kill_zone.transform.set_position(Vec2(3200, 800))
# kill_zone.transform.scale = Vec2(50, 50)
# kill_zone.rigidbody.use_gravity = False

camera = Camera(Vec2(3400, 500))
renderer = Renderer(camera)

scene.add_dynamic_object(player)
# scene.add_static_object(kill_zone)

glfw.set_scroll_callback(window, scroll_callback)

prev_time = glfw.get_time()
frame_count = 0

while not glfw.window_should_close(window):
    glfw.poll_events()

    glClearColor(0.1, 0.0, 0.2, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

    scene.render_objects(renderer, camera)
    scene.update_objects(window)
    camera.follow(player)

    # kill_zone.update_kill(scene.dyn_objects)

    frame_count += 1
    current_time = glfw.get_time()
    elapsed = current_time - prev_time

    if elapsed >= 1.0:
        fps = frame_count / elapsed
        glfw.set_window_title(window, f"PyOpenGL - FPS: {fps:.1f}")
        frame_count = 0
        prev_time = current_time

        print(f"FPS: {round(fps)}")

    glfw.swap_buffers(window)

glfw.terminate()