from math2d.vec2 import Vec2
from objects.gameobject import GameObject

class CollisionWorld:
    def __init__(self):
        self.dyn_objects = []
        self.stat_objects = []
        self.collisions = []

    def add_static_object(self, object: GameObject):
        self.stat_objects.append(object)

    def add_dynamic_object(self, object: GameObject):
        self.dyn_objects.append(object) 
    
    def update_colliders(self):
        self.collisions.clear()

        for o in self.dyn_objects:
            if hasattr(o, "is_grounded"):
                o.is_grounded = False

        for i, o1 in enumerate(self.dyn_objects):
            for o2 in self.stat_objects:
                if o1.collider.enabled and o2.collider.enabled:
                    if o1.collider.intersects(o1, o2):
                        self.collisions.append((o1, o2))
                        self.resolve_collision(o1, o2)

    def resolve_collision(self, o1, o2):
        # рухаємо лише динамічний об'єкт (поки що це той, що з гравітацією)
        if o1.rigidbody.use_gravity:
            dyn, stat = o1, o2
        elif o2.rigidbody.use_gravity:
            dyn, stat = o2, o1
        else:
            return

        l1, t1, r1, b1 = dyn.collider.get_bounds(dyn.transform)
        l2, t2, r2, b2 = stat.collider.get_bounds(stat.transform)

        # наскільки dyn зайшов у stat з кожного боку
        pen_left  = r1 - l2   # треба зсунути вліво
        pen_right = r2 - l1   # вправо
        pen_up    = b1 - t2   # вгору
        pen_down  = b2 - t1   # вниз

        m = min(pen_left, pen_right, pen_up, pen_down)

        if m == pen_up:
            dyn.transform.translate(Vec2(0, -pen_up))
            dyn.rigidbody.velocity.y = 0
            if hasattr(dyn, "is_grounded"): dyn.is_grounded = True
        elif m == pen_down:
            dyn.transform.translate(Vec2(0, pen_down))
            dyn.rigidbody.velocity.y = 0
        elif m == pen_left:
            dyn.transform.translate(Vec2(-pen_left, 0))
            dyn.rigidbody.velocity.x = 0
        else:
            dyn.transform.translate(Vec2(pen_right, 0))
            dyn.rigidbody.velocity.x = 0