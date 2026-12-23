from objects.gameobject import GameObject
from objects.player import Player

class KillObject(GameObject):
    def __init__(self, name, color = (1, 1, 1), texture=None):
        super().__init__(name, color, texture)

    def update_kill(self, objects):
        for o in objects:
            if o.collider.intersects(o, self) and hasattr(o, "is_grounded"): # is_grounded є лише у player
                self.kill(o)

    def kill(self, player: Player):
        player.die()