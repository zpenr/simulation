class Entity():
    def __init__(self, position):
        self.position = position
    def type(self):
        return self. __class__.__name__