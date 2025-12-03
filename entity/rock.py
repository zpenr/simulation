from .entity import Entity

class Rock(Entity):
    def __init__(self, position):
        super().__init__(position)