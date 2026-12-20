from math2d.vec2 import Vec2
from math2d.vec3 import Vec3
from objects.gameobject import GameObject
from render.texture import Texture
from render.camera import Camera
from OpenGL.GL import *

def vec2_to_vec3(vector: Vec2):
    return Vec3(vector.x, vector.y, 1)

def vec3_to_vec2(vector: Vec3):
    return Vec2(vector.x, vector.y)

class Renderer:
    def __init__(self, camera: Camera):
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        self.camera = camera

    def draw_rect(self, color: tuple, verts: list, texture: Texture, flip: Vec2):
        flip_x, flip_y = flip.x, flip.y

        if texture == None:
            glDisable(GL_TEXTURE_2D)
        else:
            glEnable(GL_TEXTURE_2D)
            glBindTexture(GL_TEXTURE_2D, texture.texture_id)
            
        glBegin(GL_QUADS)
        glColor3f(color[0], color[1], color[2])
        glTexCoord2f(flip_x, flip_y)
        glVertex2f(verts[0].x, verts[0].y)
        glTexCoord2f(1-flip_x, flip_y)
        glVertex2f(verts[1].x, verts[1].y)
        glTexCoord2f(1-flip_x, 1-flip_y)
        glVertex2f(verts[2].x, verts[2].y)
        glTexCoord2f(flip_x, 1-flip_y)
        glVertex2f(verts[3].x, verts[3].y)
        glEnd()

    def draw_object(self, object: GameObject):
        if object.visible and object.active:
            flip_x, flip_y = int(object.sprite_renderer.flip_x), int(object.sprite_renderer.flip_y)

            M = object.transform.get_matrix()
            verts = [vec2_to_vec3(Vec2(0, 0)),
                     vec2_to_vec3(Vec2(1, 0)),
                     vec2_to_vec3(Vec2(1, 1)),
                     vec2_to_vec3(Vec2(0, 1)),]
            transformed_verts = []

            for v in verts:
                transformed_verts.append(vec3_to_vec2(M.multiply_vector(v)))

            for i, v in enumerate(transformed_verts):
                transformed_verts[i] = self.camera.world_to_screen(v)

            self.draw_rect(object.sprite_renderer.color, transformed_verts, object.sprite_renderer.texture, Vec2(flip_x, flip_y))