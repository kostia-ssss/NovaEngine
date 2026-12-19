from render.texture import Texture

class SpriteRenderer:
    def __init__(self, color: tuple = (1, 1, 1), texture: Texture = None):
        self.color = color
        self.texture = texture
        self.flip_x = False
        self.flip_y = False