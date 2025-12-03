from .creature import Creature
import random
from ..grath import Grath
class Predator(Creature):
    def __init__(self, position, hp, max_hp, speed, strenght):
        super().__init__(position, hp, max_hp, speed)
        self.strenght = strenght

    def make_move(self,map, herbivores_coords):
        grath = Grath(map)
        current_node = (self.position[0], self.position[1])
        
        path = grath.shortest_path(current_node, herbivores_coords)
        
        if not path or len(path) <= 1:
            return
        
        next_x, next_y = path[1]  
        super().make_move(map, next_x, next_y)
        

    def bite(self, herbivore):
        herbivore.hp -= self.strenght