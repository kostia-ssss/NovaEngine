import math
from math2d.vec3 import Vec3

class Mat3:
    def __init__(self, first_row, second_row, third_row):
        self.matrix = [
            first_row,
            second_row, 
            third_row
        ]

    @staticmethod
    def identity():
        return Mat3(
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
        )

    def multiply_vector(self, vector: Vec3):
        result = [0, 0, 0]
        for i, row in enumerate(self.matrix):
            result[i] = row[0] * vector.x + row[1] * vector.y + row[2] * vector.z
        return Vec3(result[0], result[1], result[2])

    def multiply(self, other: Mat3):
        result = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        for i in range(3):
            for j in range(3):
                result[i][j] = self.matrix[i][0] * other.matrix[0][j] + \
                               self.matrix[i][1] * other.matrix[1][j] + \
                               self.matrix[i][2] * other.matrix[2][j]

        return Mat3(result[0], result[1], result[2])

    @staticmethod
    def translation(x: float, y: float):
        return Mat3(
            [1, 0, x],
            [0, 1, y],
            [0, 0, 1],
        )

    @staticmethod
    def scaling(x: float, y: float):
        return Mat3(
            [x, 0, 0],
            [0, y, 0],
            [0, 0, 1],
        )

    @staticmethod
    def rotation(degrees: float):
        radians = math.radians(degrees)
        return Mat3(
            [math.cos(radians), -math.sin(radians), 0],
            [math.sin(radians),  math.cos(radians), 0],
            [0,                  0,                 1],
        )

    def __str__(self):
        return f"{self.matrix[0]}\n{self.matrix[1]}\n{self.matrix[2]}"