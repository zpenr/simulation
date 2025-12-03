from .creature import Creature
import random
from ..grath import Grath
from ..void import Void

class Herbivore(Creature):
    def __init__(self, position, hp, max_hp, speed):
        super().__init__(position, hp, max_hp, speed)
    
    def make_move(self,map, grass_coords):
        grath = Grath(map)
        current_node = (self.position[0], self.position[1])
        
        path = grath.shortest_path(current_node, grass_coords)
        
        if not path or len(path) <= 1:
            return
        
        next_x, next_y = path[1]  
        super().make_move(map, next_x, next_y)
            
    def eat_grass(self, grass, map):
        self.hp += 10
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        map.terroty[self.position[1]][self.position[0]] = Void([self.position[1], self.position[0]])

        del grass