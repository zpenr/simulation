from ..entity import Entity
from ..void import Void

class Creature(Entity):
    def __init__(self, position, hp, max_hp,speed):
        super().__init__(position)
        self.position = position
        self.hp = hp
        self.max_hp = max_hp
        self.speed = speed
    
    def make_move(self, map, x, y):
        map.terroty[self.position[1]][self.position[0]] = Void([self.position[1], self.position[0]])
        self.position = [x,y]
        map.terroty[y][x] = self

    def is_kill(self):
        if self.hp<=0:
            return 1
        return 0
    def kill(self, map):
        map.terroty[self.position[1]][self.position[0]] = Void([self.position[1], self.position[0]])
        del self
