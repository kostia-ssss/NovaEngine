from vec2 import Vec2
from vec3 import Vec3
from gameobject import GameObject
from OpenGL.GL import *

def vec2_to_vec3(vector: Vec2):
    return Vec3(vector.x, vector.y, 1)

def vec3_to_vec2(vector: Vec3):
    return Vec2(vector.x, vector.y)

class Renderer:
    def __init__(self):
        pass

    def draw_rect(self, color: tuple, verts: list):
        glBegin(GL_QUADS)
        glColor3f(color[0], color[1], color[2])
        glVertex2f(verts[0].x, verts[0].y)
        glVertex2f(verts[1].x, verts[1].y)
        glVertex2f(verts[2].x, verts[2].y)
        glVertex2f(verts[3].x, verts[3].y)
        glEnd()

    def draw_object(self, object: GameObject):
        if object.visible and object.active:
            M = object.transform.get_matrix()
            verts = [vec2_to_vec3(Vec2(0, 0)),
                     vec2_to_vec3(Vec2(1, 0)),
                     vec2_to_vec3(Vec2(1, 1)),
                     vec2_to_vec3(Vec2(0, 1)),]
            transformed_verts = []

            for v in verts:
                transformed_verts.append(vec3_to_vec2(M.multiply_vector(v)))

            self.draw_rect(object.color, transformed_verts)