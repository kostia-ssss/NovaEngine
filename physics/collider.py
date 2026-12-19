class Collider:
    def __init__(self):
        self.enabled = True
        self.is_trigger = False

    def get_bounds(self, transform):
        x, y = transform.position.x, transform.position.y
        w, h = transform.scale.x, transform.scale.y
        return x, y, x + w, y + h   # left, top, right, bottom

    def intersects(self, object1, object2):
        l1, t1, r1, b1 = self.get_bounds(object1.transform)
        l2, t2, r2, b2 = self.get_bounds(object2.transform)
        return not (r1 < l2 or l1 > r2 or b1 < t2 or t1 > b2)