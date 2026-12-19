from PIL import Image
from OpenGL.GL import *

class Texture:
    def __init__(self, path: str):
        img = Image.open(path)
        img = img.convert("RGBA")
        self.data = img.tobytes()
        self.width = img.width
        self.height = img.height

        self.texture_id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, self.texture_id)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)

        glTexImage2D(
            GL_TEXTURE_2D,  # тип текстури
            0,              # рівень деталізації
            GL_RGBA,        # формат зберігання
            self.width,          # ширина
            self.height,         # висота
            0,              # межа
            GL_RGBA,        # формат вхідних даних
            GL_UNSIGNED_BYTE, # тип одного каналу
            self.data            # пікселі
        )