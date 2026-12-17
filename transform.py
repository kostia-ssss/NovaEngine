from vec2 import Vec2
from mat3 import Mat3

class Transform:
    def __init__(self):
        self.position = Vec2(0, 0)
        self.rotation = 0
        self.scale = Vec2(1, 1)

    def translate(self, offset: Vec2):
        self.position += offset

    def set_position(self, new_position: Vec2):
        self.position = new_position

    def rotate(self, offset: float):
        self.rotation += offset

    def get_matrix(self):
        T = Mat3.translation(self.position.x, self.position.y)
        S = Mat3.scaling(self.scale.x, self.scale.y)
        R = Mat3.rotation(self.rotation)
        M = T.multiply(R.multiply(S))
        return M

transform = Transform()
transform.set_position(Vec2(10, 20))
transform.scale = Vec2(2, 3)
transform.rotation = 90

matrix = transform.get_matrix()
print(matrix)