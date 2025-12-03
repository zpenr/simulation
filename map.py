from entity.entity import Entity
import random
from entity.rock import Rock
from entity.grass import Grass
from entity.void import Void
class Map():
    def __init__(self, high, width):
        self.high = high
        self.width = width

    def generate_void_map(self):
        self.terroty = [[Void([x,y]) for x in range(self.width)] for y in range(self.high)]
        return self.terroty


